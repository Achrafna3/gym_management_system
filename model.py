class base:
    pass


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