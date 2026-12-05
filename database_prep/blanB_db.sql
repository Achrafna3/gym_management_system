CREATE DATABASE IF NOT EXISTS gymdb;
USE gymdb;

CREATE TABLE IF NOT EXISTS formule (
    id_formule INT AUTO_INCREMENT PRIMARY KEY,
    libelle VARCHAR(100) NOT NULL,
    duree_mois INT NOT NULL,
    prix DECIMAL(8,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS adherent (
    id_adherent INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    cin VARCHAR(20) UNIQUE NOT NULL,
    date_naissance DATE,
    telephone VARCHAR(20),
    email VARCHAR(100),
    date_inscription DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS abonnement (
    id_abo INT AUTO_INCREMENT PRIMARY KEY,
    date_debut DATE NOT NULL,
    date_fin DATE NOT NULL,
    statut VARCHAR(20) NOT NULL,
    id_formule INT NOT NULL,
    id_adherent INT NOT NULL,
    FOREIGN KEY (id_formule) REFERENCES formule(id_formule),
    FOREIGN KEY (id_adherent) REFERENCES adherent(id_adherent)
);

CREATE TABLE IF NOT EXISTS paiement (
    id_paiement INT AUTO_INCREMENT PRIMARY KEY,
    date_paiement DATE NOT NULL,
    montant DECIMAL(8,2) NOT NULL,
    mode_paiement VARCHAR(30) NOT NULL,
    id_abo INT NOT NULL,
    FOREIGN KEY (id_abo) REFERENCES abonnement(id_abo)
);

CREATE TABLE IF NOT EXISTS coach (
    id_coach INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    specialite VARCHAR(100),
    telephone VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS salle (
    id_salle INT AUTO_INCREMENT PRIMARY KEY,
    nom_salle VARCHAR(50) NOT NULL,
    capacite INT NOT NULL
);

CREATE TABLE IF NOT EXISTS cours (
    id_cours INT AUTO_INCREMENT PRIMARY KEY,
    nom_cours VARCHAR(100) NOT NULL,
    jour VARCHAR(15) NOT NULL,
    heure_debut TIME NOT NULL,
    duree_min INT NOT NULL,
    capacite INT NOT NULL,
    id_coach INT NOT NULL,
    id_salle INT NOT NULL,
    FOREIGN KEY (id_coach) REFERENCES coach(id_coach),
    FOREIGN KEY (id_salle) REFERENCES salle(id_salle)
);

CREATE TABLE IF NOT EXISTS reserver (
    id_adherent INT NOT NULL,
    id_cours INT NOT NULL,
    date_reservation DATE NOT NULL,
    PRIMARY KEY (id_adherent, id_cours, date_reservation),
    FOREIGN KEY (id_adherent) REFERENCES adherent(id_adherent),
    FOREIGN KEY (id_cours) REFERENCES cours(id_cours)
);

