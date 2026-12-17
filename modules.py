import mysql.connector
import inspect
from pathlib import Path
import datetime

class erurs():
    def __init__(self,e):
       self.errur=e
       self.time=None
       self.repolocalisation=Path(".reports")
       self.txterr="report.txt"
       self.what_func_isCaus=None

    def catcher(self):
       inspector=inspect.stack()[1]
       self.what_func_isCaus=inspector.function
       lign=inspector.lineno
       self.time=datetime.datetime.now()
       therounder=f"{self.time} \t the errur whas {self.errur} from function {self.what_func_isCaus} at ligh {lign}\n"
       self.repolocalisation.mkdir( exist_ok=True)
       txt=open(self.repolocalisation/self.txterr,"a")
       txt.write(therounder)
       txt.close()

    """self.what_func_isCaus=inspect.stack()[1][3]
       lign=inspect.stack()[1][2]"""


class base():
    def connect_to_db(self, db_name=None):
        try:
            connecten = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                port="3306",
                database=db_name,
                autocommit=True
            )
            return connecten
        except Exception as e:
            
            print("CFG-001")

    def generat_demo_frame(self, connecten, option):
        cursorr = connecten.cursor()
        if option == 0:
            try:
                cursorr.execute("CREATE DATABASE salle_sport")
            except Exception:
                print("db alredy exists")
            cursorr.execute("USE salle_sport")
            quiris_vault = "database_code/frame.sql"
        elif option == 1:
            cursorr.execute("USE salle_sport")
            cursorr.execute("SELECT * FROM ADHERENT")
            safty = cursorr.fetchall()
            if len(safty) > 0:
                print("alredy run")
                return
            quiris_vault = "database_code/demo.sql"

        with open(quiris_vault, "rt") as file_connecten:
            list_of_quiris = file_connecten.read().split(";")
            for i in list_of_quiris:
                if i.strip():
                    # delet empty quries via is empty it give fauls if full give true and accept onlt true
                    cursorr.execute(i)
        print("done seccufly")

    def insert(self, connecten):
        tablename = self.__class__.__name__.strip().upper()
        dict_obj = self.__dict__
        k = list(dict_obj.keys())
        v = list(dict_obj.values())
        quiris = ",".join(k)
        quival = ",".join(["%s"] * len(v))
        connecten.cursor().execute(f"INSERT INTO {tablename} ({quiris}) VALUES ({quival})", v)
        connecten.commit()
        print("inserted seccufuly")

    # add specific show for adherent add filter by cin name prenome telephone ===bonus date inscription give bonus
    def view(self, connecten, filter_col=None, filter_val=None):
        tablename = self.__class__.__name__.strip().upper()
        # **kwarg turn allentery unlimted untry into dict
        # *arg turn all into tuples
        cursorr = connecten.cursor()
        if filter_col and filter_val:
            cursorr.execute(f"SELECT * FROM {tablename} WHERE {filter_col} = %s", (filter_val,))
        else:
            cursorr.execute(f"SELECT * FROM {tablename}")
        output = list(cursorr.fetchall())
        for row in output:
            print(row)
        return output

    def delit(self, connecten, filter_col, filter_val):
        tablename = self.__class__.__name__.strip().upper()
        connecten.cursor().execute(f"DELETE FROM {tablename} WHERE {filter_col} = %s", (filter_val,))
        connecten.commit()

    def update(self, connecten, change_col, new_val, filter_col, filter_val):
        tablename = self.__class__.__name__.strip().upper()
        connecten.cursor().execute(
            f"UPDATE {tablename} SET {change_col} = %s WHERE {filter_col} = %s",
            (new_val, filter_val)
        )
        connecten.commit()


class formule(base):
    def __init__(self, id_formule, libelle, duree_mois, prix):
        self.id_formule = id_formule
        self.libelle = libelle
        self.duree_mois = duree_mois
        self.prix = prix


class adherent(base):
    def __init__(
        self,
        nom,
        prenom,
        cin,
        date_naissance,
        telephone,
        email,
        date_inscription,
    ):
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
