# Nomiq

Application Flask de génération de surnoms à partir de deux prénoms.

## Base de données

- En local, sans `DATABASE_URL`, Nomiq utilise `surnoms.db` (SQLite).
- Avec `DATABASE_URL`, Nomiq utilise PostgreSQL, notamment Neon. Les tables sont créées automatiquement au démarrage.
- Les comptes et historiques créés sur PostgreSQL sont conservés indépendamment des redéploiements de l'application.
- Les historiques sont filtrés par `user_id` dans l'espace utilisateur.

## Installation locale

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
 copy .env.example .env
```

Dans `.env`, renseigner `DATABASE_URL` avec la chaîne de connexion Neon (ne pas la publier) et définir `SECRET_KEY` avec une longue valeur aléatoire. Pour utiliser SQLite localement, laisser `DATABASE_URL` vide.

Lancer :

```powershell
python app.py
```

Puis ouvrir http://127.0.0.1:5000.

## Déploiement Render

- Build command : `pip install -r requirements.txt`
- Start command : `gunicorn app:app`
- Variables d'environnement : `DATABASE_URL` (URL Neon complète), `SECRET_KEY` (valeur aléatoire longue), `FLASK_ENV=production`.

## Sécurité

Ne jamais partager `DATABASE_URL` ou `SECRET_KEY`, ne pas les inscrire dans le code et ne pas committer `.env`. Si le mot de passe Neon a été exposé, le réinitialiser depuis Neon.

## Important sur les données de test

La base PostgreSQL est initialisée avec des tables vides. Aucun compte ni historique SQLite n'est importé automatiquement. Le fichier SQLite local est conservé uniquement pour le développement et la sauvegarde.
