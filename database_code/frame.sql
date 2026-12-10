DROP DATABASE IF EXISTS salle_sport;
CREATE DATABASE salle_sport


USE salle_sport;

CREATE TABLE FORMULE (
    id_formule INT AUTO_INCREMENT PRIMARY KEY,
    libelle VARCHAR(100) NOT NULL,
    duree_mois INT NOT NULL,
    prix DECIMAL(10, 2) NOT NULL
);

CREATE TABLE ADHERENT (
    id_adherent INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    cin VARCHAR(20) UNIQUE NOT NULL,
    date_naissance DATE,
    telephone VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    date_inscription DATE NOT NULL
);

CREATE TABLE COACH (
    id_coach INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    specialite VARCHAR(100),
    telephone VARCHAR(20)
);

CREATE TABLE SALLE (
    id_salle INT AUTO_INCREMENT PRIMARY KEY,
    nom_salle VARCHAR(50) NOT NULL,
    capacite INT NOT NULL
);

CREATE TABLE ABONNEMENT (
    id_abo INT AUTO_INCREMENT PRIMARY KEY,
    date_debut DATE NOT NULL,
    date_fin DATE NOT NULL,
    statut ENUM('Actif', 'Expiré', 'Suspendu') NOT NULL DEFAULT 'Actif',
    id_formule INT NOT NULL,
    id_adherent INT NOT NULL,
    CONSTRAINT fk_abonnement_formule
        FOREIGN KEY (id_formule) REFERENCES FORMULE(id_formule)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_abonnement_adherent
        FOREIGN KEY (id_adherent) REFERENCES ADHERENT(id_adherent)
        
);

CREATE TABLE PAIEMENT (
    id_paiement INT AUTO_INCREMENT PRIMARY KEY,
    date_paiement DATE NOT NULL,
    montant DECIMAL(10, 2) NOT NULL,
    mode_paiement ENUM('Espèces', 'Carte Bancaire', 'Virement', 'Chèque') NOT NULL,
    id_abo INT NOT NULL,
    CONSTRAINT fk_paiement_abonnement
        FOREIGN KEY (id_abo) REFERENCES ABONNEMENT(id_abo)
        
);

CREATE TABLE COURS (
    id_cours INT AUTO_INCREMENT PRIMARY KEY,
    nom_cours VARCHAR(100) NOT NULL,
    jour ENUM('Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche') NOT NULL,
    heure_debut TIME NOT NULL,
    duree_min INT NOT NULL,
    capacite INT NOT NULL,
    id_coach INT NOT NULL,
    id_salle INT NOT NULL,
    CONSTRAINT fk_cours_coach
        FOREIGN KEY (id_coach) REFERENCES COACH(id_coach)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_cours_salle
        FOREIGN KEY (id_salle) REFERENCES SALLE(id_salle)
        
);

CREATE TABLE RESERVER (
    id_adherent INT NOT NULL,
    id_cours INT NOT NULL,
    date_reservation DATE NOT NULL,
    PRIMARY KEY (id_adherent, id_cours, date_reservation),
    CONSTRAINT fk_reserver_adherent
        FOREIGN KEY (id_adherent) REFERENCES ADHERENT(id_adherent)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_reserver_cours
        FOREIGN KEY (id_cours) REFERENCES COURS(id_cours)
      
);
