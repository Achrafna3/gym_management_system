import mysql.connector


class base:
    @staticmethod
    def connect(host, user, password, database="gymdb", port=3306):
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
        )

    @classmethod
    def select(cls, connection, filters=None):
        table = cls._table_name()
        filter_values = ()
        if filters is not None:
            if not isinstance(filters, cls):
                raise TypeError("Filters must be an instance of the selected model.")
            cls._validate_identifiers(*vars(filters))
            # None fields are left out so a partly filled model can act as a search.
            filter_values = tuple(
                (column, value)
                for column, value in vars(filters).items()
                if value is not None
            )
        where_sql, parameters = cls._where_clause(filter_values)
        query = "SELECT * FROM {}{}".format(cls._quote(table), where_sql)
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(query, parameters)
            return cursor.fetchall()
        finally:
            cursor.close()

    def insert(self, connection):
        table = self._table_name()
        values = tuple(vars(self).items())
        if not values:
            raise ValueError("At least one value is required to insert a row.")
        self._validate_identifiers(*(column for column, _ in values))

        # Read the key from MySQL so this also works with composite keys.
        primary_keys = self._primary_keys(connection, table)
        names = ", ".join(self._quote(column) for column, _ in values)
        placeholders = ", ".join("%s" for _ in values)
        query = "INSERT INTO {} ({}) VALUES ({})".format(
            self._quote(table), names, placeholders
        )
        parameters = tuple(value for _, value in values)
        _, lastrowid = self._execute_write(connection, query, parameters)
        # MySQL fills an AUTO_INCREMENT key when its value was passed as None.
        if (
            len(primary_keys) == 1
            and getattr(self, primary_keys[0]) is None
            and lastrowid is not None
        ):
            setattr(self, primary_keys[0], lastrowid)
        return lastrowid

    def update(self, connection):
        table = self._table_name()
        values = vars(self).copy()
        self._validate_identifiers(*values)
        # Ask the database which fields identify the row instead of guessing.
        primary_keys = self._primary_keys(connection, table)

        if any(values.get(column) is None for column in primary_keys):
            raise ValueError("Primary-key values are required to update a row.")
        update_values = {
            column: value
            for column, value in values.items()
            if column not in primary_keys
        }
        if not update_values:
            raise ValueError("There are no non-primary-key values to update.")

        set_sql = ", ".join(
            "{} = %s".format(self._quote(column)) for column in update_values
        )
        key_values = tuple((column, values[column]) for column in primary_keys)
        where_sql, key_parameters = self._where_clause(key_values)
        query = "UPDATE {} SET {}{}".format(
            self._quote(table), set_sql, where_sql
        )
        parameters = tuple(update_values.values()) + key_parameters
        rowcount, _ = self._execute_write(connection, query, parameters)
        return rowcount

    def delete(self, connection):
        table = self._table_name()
        values = vars(self)
        self._validate_identifiers(*values)
        # Use every primary-key field, including all three fields on reserver.
        primary_keys = self._primary_keys(connection, table)
        if any(values.get(column) is None for column in primary_keys):
            raise ValueError("Primary-key values are required to delete a row.")

        key_values = tuple((column, values[column]) for column in primary_keys)
        where_sql, parameters = self._where_clause(key_values)
        query = "DELETE FROM {}{}".format(self._quote(table), where_sql)
        rowcount, _ = self._execute_write(connection, query, parameters)
        return rowcount

    @classmethod
    def _table_name(cls):
        if cls is base:
            raise TypeError("Use a child model to access a database table.")
        cls._validate_identifiers(cls.__name__)
        return cls.__name__

    @staticmethod
    def _primary_keys(connection, table):
        cursor = connection.cursor()
        try:
            # This keeps key definitions in sync with the database schema.
            cursor.execute(
                "SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE "
                "WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s "
                "AND CONSTRAINT_NAME = 'PRIMARY' ORDER BY ORDINAL_POSITION",
                (table,),
            )
            primary_keys = tuple(row[0] for row in cursor.fetchall())
        finally:
            cursor.close()
        if not primary_keys:
            raise ValueError("No primary key was found for table {}.".format(table))
        return primary_keys

    @staticmethod
    def _validate_identifiers(*identifiers):
        for identifier in identifiers:
            # SQL parameters protect values, not table or column names.
            if (
                not isinstance(identifier, str)
                or not identifier
                or not identifier.replace("_", "").isalnum()
                or not (identifier[0].isalpha() or identifier[0] == "_")
            ):
                raise ValueError("Invalid SQL identifier: {!r}".format(identifier))

    @classmethod
    def _where_clause(cls, filters):
        if not filters:
            return "", ()

        conditions = []
        parameters = []
        for column, value in filters:
            cls._validate_identifiers(column)
            # SQL needs IS NULL for null checks; other values use placeholders.
            if value is None:
                conditions.append("{} IS NULL".format(cls._quote(column)))
            else:
                conditions.append("{} = %s".format(cls._quote(column)))
                parameters.append(value)
        return " WHERE " + " AND ".join(conditions), tuple(parameters)

    @staticmethod
    def _quote(identifier):
        return "`{}`".format(identifier)

    @staticmethod
    def _execute_write(connection, query, parameters):
        cursor = connection.cursor()
        try:
            cursor.execute(query, parameters)
            connection.commit()
            return cursor.rowcount, cursor.lastrowid
        except mysql.connector.Error:
            # Don't leave a failed write half-applied.
            connection.rollback()
            raise
        finally:
            cursor.close()


class formule(base):
    def __init__(self, id_formule, libelle, duree_mois, prix):
        self.id_formule = id_formule
        self.libelle = libelle
        self.duree_mois = duree_mois
        self.prix = prix


class adherent(base):
    def __init__(
        self,
        id_adherent,
        nom,
        prenom,
        cin,
        date_naissance,
        telephone,
        email,
        date_inscription,
    ):
        self.id_adherent = id_adherent
        self.nom = nom
        self.prenom = prenom
        self.cin = cin
        self.date_naissance = date_naissance
        self.telephone = telephone
        self.email = email
        self.date_inscription = date_inscription


class abonnement(base):
    def __init__(self, id_abo, date_debut, date_fin, statut, id_formule, id_adherent):
        self.id_abo = id_abo
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.statut = statut
        self.id_formule = id_formule
        self.id_adherent = id_adherent


class paiement(base):
    def __init__(self, id_paiement, date_paiement, montant, mode_paiement, id_abo):
        self.id_paiement = id_paiement
        self.date_paiement = date_paiement
        self.montant = montant
        self.mode_paiement = mode_paiement
        self.id_abo = id_abo


class coach(base):
    def __init__(self, id_coach, nom, prenom, specialite, telephone):
        self.id_coach = id_coach
        self.nom = nom
        self.prenom = prenom
        self.specialite = specialite
        self.telephone = telephone


class salle(base):
    def __init__(self, id_salle, nom_salle, capacite):
        self.id_salle = id_salle
        self.nom_salle = nom_salle
        self.capacite = capacite


class cours(base):
    def __init__(
        self,
        id_cours,
        nom_cours,
        jour,
        heure_debut,
        duree_min,
        capacite,
        id_coach,
        id_salle,
    ):
        self.id_cours = id_cours
        self.nom_cours = nom_cours
        self.jour = jour
        self.heure_debut = heure_debut
        self.duree_min = duree_min
        self.capacite = capacite
        self.id_coach = id_coach
        self.id_salle = id_salle


class reserver(base):
    def __init__(self, id_adherent, id_cours, date_reservation):
        self.id_adherent = id_adherent
        self.id_cours = id_cours
        self.date_reservation = date_reservation