import json
import os
from flask import Flask, render_template, request, redirect, url_for, flash

from surnom import surnom
from database import enregistrer_surnom, lister_surnoms

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "cle-de-developpement-a-changer")

# ---------------------------------------------------------------------------
# 1. Page d'accueil : formulaire de saisie
# ---------------------------------------------------------------------------
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# ---------------------------------------------------------------------------
# 2. Génération des surnoms (traitement du formulaire)
# ---------------------------------------------------------------------------
@app.route("/generer", methods=["POST"])
def generer():
    prenom1 = request.form.get("prenom1", "").strip()
    prenom2 = request.form.get("prenom2", "").strip()
    theme = request.form.get("theme", "neutre").strip()

    # Validation des entrées
    if not prenom1 or not prenom2:
        flash("Les deux prénoms sont obligatoires.", "error")
        return redirect(url_for("index"))

    if not any(c.isalpha() for c in prenom1) or not any(c.isalpha() for c in prenom2):
        flash("Les prénoms doivent contenir au moins une lettre.", "error")
        return redirect(url_for("index"))

    # Génération des propositions via le module surnom
    resultats = surnom(prenom1, prenom2, theme)

    if not resultats:
        flash("Aucun surnom n'a pu être généré pour ces prénoms et ce thème.", "error")
        return redirect(url_for("index"))

    return render_template(
        "resultat.html",
        prenom1=prenom1,
        prenom2=prenom2,
        theme=theme,
        resultats=resultats,
    )


# ---------------------------------------------------------------------------
# 3. Enregistrement du favori et de la proposition utilisateur
# ---------------------------------------------------------------------------
@app.route("/enregistrer", methods=["POST"])
def enregistrer():
    prenom1 = request.form.get("prenom1", "").strip()
    prenom2 = request.form.get("prenom2", "").strip()
    theme = request.form.get("theme", "neutre").strip()
    surnom_prefere = request.form.get("surnom_prefere", "").strip() or None
    surnom_utilisateur = request.form.get("surnom_utilisateur", "").strip() or None

    # Récupération de la liste complète des propositions (stockée en hidden)
    propositions_json = request.form.get("propositions", "[]")
    try:
        propositions = json.loads(propositions_json)
    except Exception:
        propositions = []

    if not prenom1 or not prenom2:
        flash("Données manquantes pour l'enregistrement.", "error")
        return redirect(url_for("index"))

    enregistrer_surnom(
        prenom1=prenom1,
        prenom2=prenom2,
        theme=theme,
        propositions=propositions,
        preference=surnom_prefere,
        proposition_utilisateur=surnom_utilisateur,
        methode="combinaison",
    )

    flash("Vos données ont été enregistrées avec succès !", "success")
    return redirect(url_for("historique"))


# ---------------------------------------------------------------------------
# 4. Historique des enregistrements
# ---------------------------------------------------------------------------
@app.route("/historique")
def historique():
    enregistrements = lister_surnoms()

    # Parse le JSON des propositions pour chaque enregistrement
    for enregistrement in enregistrements:
        try:
            enregistrement["propositions_liste"] = json.loads(
                enregistrement.get("propositions") or "[]"
            )
        except Exception:
            enregistrement["propositions_liste"] = []

    return render_template(
        "historique.html", enregistrements=enregistrements
    )


if __name__ == "__main__":
    app.run(debug=True)

