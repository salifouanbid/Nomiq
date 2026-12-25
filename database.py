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
            date_creation TEXT NOT NULL
        )
        """)

        connexion.commit()


# 2. Enregistrement des données
def enregistrer_surnom(
    prenom1,
    prenom2,
    theme,
    propositions,
    preference,
    proposition_utilisateur,
    methode="combinaison"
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
            prenom1,
            prenom2,
            theme,
            propositions,
            surnom_prefere,
            surnom_utilisateur,
            methode,
            date_creation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            prenom1,
            prenom2,
            theme,
            propositions_json,
            preference or None,
            proposition_utilisateur or None,
            methode,
            date_actuelle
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



# 4. Lister les enregistrements (retourne une liste de dicts pour Flask)
def lister_surnoms():

    with sqlite3.connect("surnoms.db") as connexion:

        connexion.row_factory = sqlite3.Row

        curseur = connexion.cursor()

        curseur.execute("SELECT * FROM surnoms ORDER BY date_creation DESC")

        return [dict(ligne) for ligne in curseur.fetchall()]
# 4. Initialisation automatique
initialiser_base()