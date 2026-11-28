# Surnom — Générateur de surnoms personnalisés

Petit programme Python qui génère des surnoms originaux à partir de deux prénoms et d'un thème choisi (amour, amitié, fraternité, famille, admiration, complicité, encouragement, humour…). Chaque proposition est notée sur 100 selon des critères linguistiques (longueur, équilibre voyelles/consonnes, prononciation, structure des syllabes…). Le surnom préféré et une proposition personnelle peuvent être enregistrés dans une base SQLite locale.

---

## ✨ Fonctionnalités

- Génération de 100 combinaisons par exécution
- 8 thèmes prédéfinis avec reconnaissance de synonymes
- Notation qualité de chaque surnom (sur 100)
- Choix d'un surnom préféré parmi les propositions
- Possibilité d'ajouter une proposition personnelle
- Historique des enregistrements dans `surnoms.db` (SQLite)
- Normalisation des accents et de la casse

---

## 📦 Installation

### Prérequis

- Python 3.8+
- Aucun module externe requis (uniquement la bibliothèque standard)

### Cloner le dépôt

```powershell
git clone https://github.com/ton-utilisateur/surnom.git
cd surnom
```

> Remplace `ton-utilisateur` par ton nom d'utilisateur GitHub ou GitLab.

### Environnement virtuel (recommandé)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

---

## 🚀 Utilisation

Lance le programme :

```powershell
python surnom.py
```

### Exemple d'utilisation

```text
====================================
       NICKNAME GENERATOR AI
====================================

Entrez le premier prénom : Laureen
Entrez le deuxième prénom : Elora

Quel est votre thème ? (amour, amitié, fraternité, famille,
admiration, complicité, encouragement, humour...) : amitié

====================================
       MEILLEURS SURNOMS
====================================

1. elbestie | Qualité linguistique : 78/100
2. bestielora | Qualité linguistique : 72/100
3. laurebest | Qualité linguistique : 70/100
4. elorabest | Qualité linguistique : 68/100
5. bestelaure | Qualité linguistique : 65/100

Entrez le numéro de votre surnom préféré (Entrée pour ignorer) : 1

Proposez un surnom que vous trouvez plus adapté (Entrée pour ignorer) : bestfriend

====================================
Merci pour votre contribution !
====================================
```

Les données sont automatiquement enregistrées dans `surnoms.db` (table `surnoms`).

---

## 🗂️ Structure du projet

```
surnom/
├── surnom.py        # Logique de génération et interface CLI
├── database.py      # Gestion de la base SQLite (création, insertion, lecture)
├── surnoms.db       # Base de données locale (générée automatiquement, ignorée par Git)
├── .gitignore       # Fichiers exclus du dépôt
└── README.md        # Ce fichier
```

---

## 🗄️ Base de données

Le module `database.py` crée automatiquement la table `surnoms` à la première exécution :

| Colonne | Type | Description |
|---------|------|-------------|
| `id` | INTEGER PRIMARY KEY | Identifiant unique |
| `prenom1` | TEXT | Premier prénom saisi |
| `prenom2` | TEXT | Deuxième prénom saisi |
| `theme` | TEXT | Thème choisi |
| `propositions` | TEXT | Liste JSON des 5 surnoms proposés |
| `surnom_prefere` | TEXT | Surnom choisi par l'utilisateur |
| `surnom_utilisateur` | TEXT | Proposition personnelle de l'utilisateur |
| `methode` | TEXT | Méthode de génération |
| `date_creation` | TEXT | Horodatage de l'enregistrement |

Le fichier `surnoms.db` est exclu du versioning via `.gitignore`.

---

## 🧠 Thèmes disponibles

| Thème | Synonymes reconnus |
|-------|-------------------|
| amour | love, romance, romantique |
| amitié | ami, amis, amical |
| fraternité | frere, soeur |
| famille | (aucun) |
| admiration | respect |
| complicité | complice |
| encouragement | motivation |
| humour | (aucun) |
| neutre | fallback par défaut |

---

## 📄 Licence

Ce projet est sous licence [MIT](LICENSE). Ajoute un fichier `LICENSE` à la racine si tu souhaites appliquer une licence spécifique.

---

## 👤 Auteur

Projet développé par **surnom**.

---

## 🔗 Liens

- Dépôt distant : [GitHub / GitLab] (à renseigner après création du dépôt distant)

---

## 🛠️ Développement

```powershell
# Vérifier la syntaxe sans exécuter
python -m py_compile surnom.py database.py

# Consulter l'historique des enregistrements (optionnel)
python -c "from database import afficher_surnoms; afficher_surnoms()"
```