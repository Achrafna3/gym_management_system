# 🏋️‍♂️ GymManager Pro — Système de Gestion de Salle de Sport

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=fff)](#)


> **Application desktop développée en Python et MySQL** pour automatiser la gestion administrative, financière et le contrôle d'accès par empreinte digitale (ou code PIN) d'une salle de sport classique.

---

## 📋 1. Contexte & Problématique

### 🎯 Situation
Ce projet consiste à concevoir une solution logicielle dédiée aux salles de sport traditionnelles équipées de matériel standard (machines de musculation classiques, poids libres, barres, tapis de course standards). Le seul dispositif matériel externe connecté au poste d'accueil est un **lecteur d'empreinte digitale USB** (ou un lecteur de badge / code PIN) permettant d'identifier rapidement les membres à l'entrée.

### ⚠️ Problématique
La gestion manuelle (registres papier, fichiers Excel) entraîne :
* Des ralentissements et files d'attente à l'accueil aux heures de pointe.
* Des oublis dans le suivi et le renouvellement des abonnements.
* Des risques de fraude (accès de personnes dont l'abonnement est expiré).
* Une difficulté à suivre l'état du matériel et les programmes attribués par les coachs.

---

## ✨ 2. Expression des Besoins

### 🛡️ Administrateur & Réceptionniste
* **Gestion des utilisateurs :** Ajout, modification, suppression et recherche des adhérents et des coachs.
* **Enrôlement d'accès :** Association d'une empreinte digitale (via capteur USB) ou d'un code PIN unique lors de l'inscription d'un membre.
* **Contrôle d'accès instantané :** Validation automatique à l'entrée (écran vert si abonnement valide, alerte rouge si expiré).
* **Gestion financière :** Création et renouvellement des abonnements, suivi des paiements et génération de reçus PDF.
* **Tableau de bord :** Visualisation du chiffre d'affaires mensuel, des abonnements expirés et de l'historique des présences.
* **Inventaire matériel :** Suivi des équipements classiques (tapis, bancs, poulies) et gestion de leur état (fonctionnel ou en maintenance).

### 📋 Coach Sportif
* Consultation de la liste des adhérents inscrits.
* Création et attribution de fiches d'entraînement personnalisées (exercices, séries, répétitions).

### 🏃 Adhérent (Membre)
* Identification rapide à l'accueil par empreinte digitale ou code PIN.
* Consultation de la date de fin d'abonnement et récupération de son programme d'entraînement.

### ⚙️ Exigences Non-Fonctionnelles
* **Rapidité :** Temps de vérification d'accès inférieur à `1,5 seconde`.
* **Ergonomie :** Interface moderne, sombre/claire, intuitive pour le personnel d'accueil.
* **Sécurité :** Mots de passe hachés (`bcrypt`) et stockage sécurisé des identifiants biométriques.

---

## 📏 3. Règles de Gestion (RG)

* **`RG1` — Contrôle d'accès :** L'accès est autorisé uniquement si l'abonnement du membre est actif et valide à la date du jour. Dans le cas contraire, une alerte bloque le passage.
* **`RG2` — Anti-doublon :** Une même empreinte ou un même code PIN ne peut pas valider deux entrées consécutives dans un intervalle de moins de **2 heures**.
* **`RG3` — Alerte d'expiration :** Un avertissement visuel s'affiche à l'accueil dès qu'il reste **3 jours ou moins** avant la fin de l'abonnement.
* **`RG4` — Unicité :** Chaque adhérent dispose d'un identifiant biométrique (template d'empreinte) ou code PIN strictement unique.
* **`RG5` — Maintenance matériel :** Tout équipement déclaré hors service ou en maintenance reste visible dans l'inventaire avec un statut d'indisponibilité.

---

## 🛠️ 4. Stack Technique (CDCT)

* **Langage :** Python 3.x
* **Base de Données :** MySQL (via XAMPP, WAMP ou MySQL Server)
* **Interface Graphique (GUI) :** `CustomTkinter` / `Tkinter`
* **Connecteur BDD :** `mysql-connector-python`
* **Authentification :** `pyfingerprint` (capteur optique USB type R307) ou saisie clavier / lecteur RFID USB
* **Statistiques :** `matplotlib` (graphiques de revenus et fréquentation)
* **Export PDF :** `fpdf` ou `reportlab` (reçus et fiches programmes)
* **Sécurité :** `bcrypt` (chiffrement des mots de passe)

---

## 🗄️ 5. Architecture de la Base de Données (MySQL)

Le modèle relationnel repose sur **6 tables principales** :

* **`utilisateurs`** *(Comptes Administrateurs et Coachs)*
  * `id_user` (PK), `nom_complet`, `login` (Unique), `mot_de_passe`, `role` (`admin` | `coach`)
* **`membres`** *(Adhérents de la salle)*
  * `id_membre` (PK), `nom`, `prenom`, `telephone`, `date_inscription`, `auth_token` (Unique), `statut_compte` (`actif` | `inactif`)
* **`abonnements`** *(Paiements et durées)*
  * `id_abonnement` (PK), `id_membre` (FK), `type_abonnement` (`mensuel` | `trimestriel` | `semestriel` | `annuel`), `prix_paye`, `date_debut`, `date_fin`
* **`pointages`** *(Historique des passages à l'accueil)*
  * `id_pointage` (PK), `id_membre` (FK), `date_heure_passage`, `resultat` (`autorise` | `refuse`)
* **`programmes_entrainement`** *(Fiches d'exercices créées par les coachs)*
  * `id_programme` (PK), `id_membre` (FK), `id_coach` (FK), `titre`, `details_exercices`, `date_creation`
* **`equipements`** *(Inventaire du matériel classique)*
  * `id_equipement` (PK), `nom_machine`, `categorie` (`cardio` | `musculation` | `poids_libres`), `etat` (`fonctionnel` | `en_maintenance` | `hors_service`)

---

## 🚀 6. Installation & Lancement Rapide

### 1. Cloner le dépôt
```bash
git clone https://github.com/Achrafna3/gym_management_system
cd gym_management_system
```

### 2. Installer les dépendances Python
```bash
python -m pip install -r requirment.txt
```

### 3. Configurer la Base de Données
1. Démarrer le serveur **MySQL** (via XAMPP/WAMP ou service local).
2. Exécuter `database_prep/blanB_db.sql` pour créer la base `gymdb` et ses tables.
3. Fournir l'hôte, le nom d'utilisateur et le mot de passe MySQL à `base.connect`
   dans `main.py`. Ne pas enregistrer un vrai mot de passe dans le dépôt.

### Opérations sur les données

La classe parente `base` dans `model.py` fournit les opérations `insert`, `select`,
`update` et `delete` pour les tables `formule`, `adherent`, `abonnement`, `paiement`,
`coach`, `salle`, `cours` et `reserver`. La table `coach` représente le personnel
sportif défini par le schéma.

```python
from model import adherent, base

connection = base.connect(
    host="localhost",
    user="votre_utilisateur_mysql",
    password="votre_mot_de_passe",
)
try:
    new_adherent = adherent(
        None, "Ali", "Sara", "AB123456", None, None, None, "2026-12-05"
    )
    new_adherent.insert(connection)
    recherche = adherent(
        None, "Ali", None, None, None, None, None, None
    )
    adherents = adherent.select(connection, recherche)
finally:
    connection.close()
```

`insert`, `update` et `delete` s'appellent sur un objet enfant. `select` s'appelle sur
la classe souhaitée, avec un objet de cette classe comme filtre optionnel, et retourne
des dictionnaires. Les attributs `None` de l'objet filtre sont ignorés. Les méthodes
`update` et `delete` retournent le nombre de lignes affectées. Les clés primaires sont
lues depuis le schéma MySQL. Les valeurs envoyées aux requêtes sont paramétrées.

### 4. Lancer l'application
```bash
python main.py
```

---

## 📂 7. Structure du Projet

```text


---

## 👨‍💻 Auteur
Développé dans le cadre d'un projet de gestion logicielle **Python & MySQL**.
