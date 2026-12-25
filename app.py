import json
import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

from surnom import surnom
from database import (
    enregistrer_surnom,
    lister_surnoms,
    creer_utilisateur,
    obtenir_utilisateur_par_email,
    obtenir_utilisateur_par_id,
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or (
    "cle-locale-nomiq-a-remplacer" if os.environ.get("FLASK_ENV") != "production"
    else None
)
if not app.secret_key:
    raise RuntimeError("La variable SECRET_KEY doit être définie en production.")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("FLASK_ENV") == "production",
)

# ---------------------------------------------------------------------------
# AUTHENTIFICATION
# ---------------------------------------------------------------------------
def login_required(f):
    """Décorateur pour protéger les routes réservées aux utilisateurs connectés."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            flash("Veuillez vous connecter pour accéder à cette page.", "error")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


def get_current_user():
    """Retourne l'utilisateur actuellement connecté ou None."""
    user_id = session.get("user_id")
    if user_id:
        return obtenir_utilisateur_par_id(user_id)
    return None

# ---------------------------------------------------------------------------
# 1. PAGE D'ACCUEIL (publique) - redirige vers login si pas connecté
# ---------------------------------------------------------------------------
@app.route("/", methods=["GET"])
def index():
    """Page d'accueil publique, accessible avec ou sans session."""
    user = get_current_user() if "user_id" in session else None
    return render_template("index.html", user=user)


# ---------------------------------------------------------------------------
# 2. TABLEAU DE BORD (protégé) - formulaire de saisie + génération
# ---------------------------------------------------------------------------
@app.route("/tableau-de-bord", methods=["GET", "POST"])
@login_required
def tableau_de_bord():
    user = get_current_user()

    if request.method == "POST":
        prenom1 = request.form.get("prenom1", "").strip()
        prenom2 = request.form.get("prenom2", "").strip()
        theme = request.form.get("theme", "neutre").strip()

        if not prenom1 or not prenom2:
            flash("Les deux prénoms sont obligatoires.", "error")
            return render_template("tableau_de_bord.html", user=user)

        if not any(c.isalpha() for c in prenom1) or not any(c.isalpha() for c in prenom2):
            flash("Les prénoms doivent contenir au moins une lettre.", "error")
            return render_template("tableau_de_bord.html", user=user)

        resultats = surnom(prenom1, prenom2, theme)

        if not resultats:
            flash("Aucun surnom n'a pu être généré pour ces prénoms et ce thème.", "error")
            return render_template("tableau_de_bord.html", user=user)

        return render_template(
            "resultat.html",
            user=user,
            prenom1=prenom1,
            prenom2=prenom2,
            theme=theme,
            resultats=resultats,
        )

    return render_template("tableau_de_bord.html", user=user)


# ---------------------------------------------------------------------------
# 3. ENREGISTREMENT (protégé)
# ---------------------------------------------------------------------------
@app.route("/enregistrer", methods=["POST"])
@login_required
def enregistrer():
    user = get_current_user()

    prenom1 = request.form.get("prenom1", "").strip()
    prenom2 = request.form.get("prenom2", "").strip()
    theme = request.form.get("theme", "neutre").strip()
    surnom_prefere = request.form.get("surnom_prefere", "").strip() or None
    surnom_utilisateur = request.form.get("surnom_utilisateur", "").strip() or None

    propositions_json = request.form.get("propositions", "[]")
    try:
        propositions = json.loads(propositions_json)
    except Exception:
        propositions = []

    if not prenom1 or not prenom2:
        flash("Données manquantes pour l'enregistrement.", "error")
        return redirect(url_for("tableau_de_bord"))

    enregistrer_surnom(
        prenom1=prenom1,
        prenom2=prenom2,
        theme=theme,
        propositions=propositions,
        preference=surnom_prefere,
        proposition_utilisateur=surnom_utilisateur,
        methode="combinaison",
        user_id=user["id"],
    )

    flash("Vos données ont été enregistrées avec succès !", "success")
    return redirect(url_for("historique"))


# ---------------------------------------------------------------------------
# 4. HISTORIQUE (protégé, filtré par utilisateur)
# ---------------------------------------------------------------------------
@app.route("/historique")
@login_required
def historique():
    user = get_current_user()
    enregistrements = lister_surnoms(user_id=user["id"])

    for enregistrement in enregistrements:
        try:
            enregistrement["propositions_liste"] = json.loads(
                enregistrement.get("propositions") or "[]"
            )
        except Exception:
            enregistrement["propositions_liste"] = []

    return render_template(
        "historique.html",
        user=user,
        enregistrements=enregistrements,
    )


# ---------------------------------------------------------------------------
# 5. INSCRIPTION
# ---------------------------------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("tableau_de_bord"))

    if request.method == "POST":
        nom = request.form.get("nom", "").strip()
        email = request.form.get("email", "").strip().lower()
        genre = request.form.get("genre", "").strip()
        mot_de_passe = request.form.get("mot_de_passe", "")
        confirmation = request.form.get("confirmation", "")

        if not nom or not email or not genre or not mot_de_passe:
            flash("Tous les champs sont obligatoires.", "error")
            return render_template("register.html")

        if mot_de_passe != confirmation:
            flash("Les mots de passe ne correspondent pas.", "error")
            return render_template("register.html")

        if obtenir_utilisateur_par_email(email):
            flash("Cet email est déjà utilisé.", "error")
            return render_template("register.html")

        mot_de_passe_hash = generate_password_hash(mot_de_passe)
        creer_utilisateur(nom, email, genre, mot_de_passe_hash)

        flash("Compte créé avec succès ! Vous pouvez vous connecter.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------------------------------------------------------------------
# 6. CONNEXION
# ---------------------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("tableau_de_bord"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        mot_de_passe = request.form.get("mot_de_passe", "")

        if not email or not mot_de_passe:
            flash("Veuillez entrer votre email et votre mot de passe.", "error")
            return render_template("login.html")

        utilisateur = obtenir_utilisateur_par_email(email)

        if not utilisateur or not check_password_hash(
            utilisateur["mot_de_passe_hash"], mot_de_passe
        ):
            flash("Email ou mot de passe incorrect.", "error")
            return render_template("login.html")

        session.clear()
        session["user_id"] = utilisateur["id"]
        session["user_nom"] = utilisateur["nom"]
        session["user_genre"] = utilisateur["genre"]

        flash(f"Bienvenue {utilisateur['nom']} !", "success")
        return redirect(url_for("tableau_de_bord"))

    return render_template("login.html")


# ---------------------------------------------------------------------------
# 7. DÉCONNEXION
# ---------------------------------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    flash("Vous avez été déconnecté.", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)

