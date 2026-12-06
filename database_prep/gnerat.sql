-- 1. FORMULE (Parent)
INSERT INTO FORMULE (id_formule, libelle, duree_mois, prix) VALUES
(1, 'Mensuel Standard', 1, 250.00),
(2, 'Trimestriel Plus', 3, 650.00),
(3, 'Annuel VIP', 12, 2200.00);

-- 2. ADHERENT (Parent)
INSERT INTO ADHERENT (id_adherent, nom, prenom, cin, date_naissance, telephone, email, date_inscription) VALUES
(1, 'El Amrani', 'Youssef', 'K123456', '1998-05-14', '0661123456', 'youssef.amrani@email.com', '2026-01-10'),
(2, 'Bennani', 'Salma', 'L654321', '2000-09-22', '0662987654', 'salma.bennani@email.com', '2026-02-01'),
(3, 'Tazi', 'Omar', 'M789012', '1995-11-03', '0663456789', 'omar.tazi@email.com', '2026-02-15');

-- 3. COACH (Parent)
INSERT INTO COACH (id_coach, nom, prenom, specialite, telephone) VALUES
(1, 'Mansouri', 'Karim', 'Musculation & CrossFit', '0670112233'),
(2, 'Chraibi', 'Nadia', 'Yoga & Pilates', '0671445566'),
(3, 'Alaoui', 'Mehdi', 'Boxe & Cardio', '0672778899');

-- 4. SALLE (Parent)
INSERT INTO SALLE (id_salle, nom_salle, capacite) VALUES
(1, 'Salle Atlas', 25),
(2, 'Studio Zen', 15),
(3, 'Ring Cardio', 20);

-- 5. ABONNEMENT (Child of FORMULE & ADHERENT)
INSERT INTO ABONNEMENT (id_abo, date_debut, date_fin, statut, id_formule, id_adherent) VALUES
(1, '2026-01-10', '2026-04-10', 'Actif', 2, 1),
(2, '2026-02-01', '2027-02-01', 'Actif', 3, 2),
(3, '2026-02-15', '2026-03-15', 'Expire', 1, 3);

-- 6. PAIEMENT (Child of ABONNEMENT)
INSERT INTO PAIEMENT (id_paiement, date_paiement, montant, mode_paiement, id_abo) VALUES
(1, '2026-01-10', 650.00, 'Carte Bancaire', 1),
(2, '2026-02-01', 1200.00, 'Especes', 2),
(3, '2026-03-01', 1000.00, 'Virement', 2),
(4, '2026-02-15', 250.00, 'Especes', 3);

-- 7. COURS (Child of COACH & SALLE)
INSERT INTO COURS (id_cours, nom_cours, jour, heure_debut, duree_min, capacite, id_coach, id_salle) VALUES
(1, 'CrossFit Intensif', 'Lundi', '18:00:00', 60, 20, 1, 1),
(2, 'Yoga Matinal', 'Mercredi', '09:30:00', 45, 15, 2, 2),
(3, 'Boxe Thai', 'Vendredi', '19:00:00', 60, 18, 3, 3);

-- 8. RESERVER (Child of ADHERENT & COURS)
INSERT INTO RESERVER (id_adherent, id_cours, date_reservation) VALUES
(1, 1, '2026-03-10 14:20:00'),
(2, 2, '2026-03-11 08:15:00'),
(1, 3, '2026-03-12 16:45:00'),
(3, 1, '2026-03-12 17:00:00');
