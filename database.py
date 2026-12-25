import sqlite3
import json
from datetime import datetime


# 1. Initialisation de la base de données
def initialiser_base():

    with sqlite3.connect("surnoms.db") as connexion:

        curseur = connexion.cursor()

        curseur.execute("""
        CREATE TABLE IF NOT EXISTS surnoms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prenom1 TEXT NOT NULL,
            prenom2 TEXT NOT NULL,
            theme TEXT NOT NULL,
            propositions TEXT NOT NULL,
            surnom_prefere TEXT,
            surnom_utilisateur TEXT,
            methode TEXT,
            date_creation TEXT NOT NULL,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES utilisateurs(id)
        )
        """)

        # Migration : ajouter user_id si la table existe déjà sans cette colonne
        try:
            curseur.execute("ALTER TABLE surnoms ADD COLUMN user_id INTEGER")
        except sqlite3.OperationalError:
            pass  # La colonne existe déjà


# 2. Enregistrement des données
def enregistrer_surnom(
    prenom1,
    prenom2,
    theme,
    propositions,
    preference,
    proposition_utilisateur,
    methode="combinaison",
    user_id=None
):

    date_actuelle = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # Transformation de la liste en texte JSON
    propositions_json = json.dumps(
        propositions,
        ensure_ascii=False
    )

    with sqlite3.connect("surnoms.db") as connexion:

        curseur = connexion.cursor()

        curseur.execute("""
            INSERT INTO surnoms (
                prenom1, prenom2, theme, propositions,
                surnom_prefere, surnom_utilisateur, methode,
                date_creation, user_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            prenom1,
            prenom2,
            theme,
            propositions_json,
            preference or None,
            proposition_utilisateur or None,
            methode,
            date_actuelle,
            user_id
        ))

        connexion.commit()

    print("Données enregistrées avec succès !")


# 3. Consultation des données
def afficher_surnoms():

    with sqlite3.connect("surnoms.db") as connexion:

        curseur = connexion.cursor()

        curseur.execute("SELECT * FROM surnoms")

        resultats = curseur.fetchall()

        for ligne in resultats:
            print(ligne)



# 4. Lister les enregistrements (filtrée par utilisateur si connecté)
def lister_surnoms(user_id=None):

    with sqlite3.connect("surnoms.db") as connexion:

        connexion.row_factory = sqlite3.Row

        curseur = connexion.cursor()

        if user_id is not None:
            curseur.execute(
                "SELECT * FROM surnoms WHERE user_id = ? ORDER BY date_creation DESC",
                (user_id,)
            )
        else:
            curseur.execute("SELECT * FROM surnoms ORDER BY date_creation DESC")

        return [dict(ligne) for ligne in curseur.fetchall()]
# ============================================================
# 1B. INITIALISATION UTILISATEURS
# ============================================================
def initialiser_utilisateurs():

    with sqlite3.connect("surnoms.db") as connexion:

        curseur = connexion.cursor()

        curseur.execute("""
        CREATE TABLE IF NOT EXISTS utilisateurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            genre TEXT NOT NULL,
            mot_de_passe_hash TEXT NOT NULL,
            date_inscription TEXT NOT NULL
        )
        """)

        connexion.commit()


# Initialisation automatique des deux schémas
initialiser_base()
initialiser_utilisateurs()


# ============================================================
# 2. GESTION DES UTILISATEURS
# ============================================================
def creer_utilisateur(nom, email, genre, mot_de_passe_hash):

    date_inscription = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sqlite3.connect("surnoms.db") as connexion:

        curseur = connexion.cursor()
        curseur.execute("""
            INSERT INTO utilisateurs (nom, email, genre, mot_de_passe_hash, date_inscription)
            VALUES (?, ?, ?, ?, ?)
        """, (nom, email, genre, mot_de_passe_hash, date_inscription))
        connexion.commit()
        return curseur.lastrowid


def obtenir_utilisateur_par_email(email):

    with sqlite3.connect("surnoms.db") as connexion:

        connexion.row_factory = sqlite3.Row
        curseur = connexion.cursor()
        curseur.execute("SELECT * FROM utilisateurs WHERE email = ?", (email,))
        ligne = curseur.fetchone()
        return dict(ligne) if ligne else None


def obtenir_utilisateur_par_id(user_id):

    with sqlite3.connect("surnoms.db") as connexion:

        connexion.row_factory = sqlite3.Row
        curseur = connexion.cursor()
        curseur.execute("SELECT * FROM utilisateurs WHERE id = ?", (user_id,))
        ligne = curseur.fetchone()
        return dict(ligne) if ligne else None