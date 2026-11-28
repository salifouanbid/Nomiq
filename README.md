# surnom

Générateur de surnoms en ligne de commande. À partir de deux prénoms et d'un thème, le programme propose une liste de surnoms notés selon des critères linguistiques (longueur, équilibre voyelles/consonnes, prononciation, structure des syllabes). Les résultats peuvent être enregistrés dans une base de données SQLite locale.

## Installation

Le projet utilise uniquement la bibliothèque standard Python (Python 3.8+). Aucun module externe n'est requis.

```bash
git clone https://github.com/utilisateur/surnom.git
cd surnom
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
.\venv\Scripts\activate
```

## Utilisation

```bash
python surnom.py
```

Le programme demande successivement :

1. le premier prénom
2. le deuxième prénom
3. un thème (amour, amitié, fraternité, famille, admiration, complicité, encouragement, humour, ou neutre par défaut)

Il affiche ensuite les 5 meilleures propositions avec une note sur 100, puis propose d'enregistrer un surnom préféré et une proposition personnelle dans `surnoms.db`.

## Thèmes reconnus

| Thème | Synonymes acceptés |
|-------|--------------------|
| amour | love, romance, romantique |
| amitié | ami, amis, amical |
| fraternité | frere, soeur |
| famille | — |
| admiration | respect |
| complicité | complice |
| encouragement | motivation |
| humour | — |
| neutre | fallback par défaut |

## Structure du projet

```
surnom/
├── surnom.py    # génération de surnoms, notation, interface CLI
├── database.py  # création et gestion de la base SQLite (surnoms.db)
├── surnoms.db   # base de données locale (générée automatiquement, exclue du dépôt)
├── .gitignore
└── README.md
```

## Base de données

La table `surnoms` contient les colonnes suivantes :

- `id` INTEGER PRIMARY KEY
- `prenom1` TEXT
- `prenom2` TEXT
- `theme` TEXT
- `propositions` TEXT (JSON)
- `surnom_prefere` TEXT
- `surnom_utilisateur` TEXT
- `methode` TEXT
- `date_creation` TEXT

Le fichier `surnoms.db` est créé automatiquement à la première exécution et exclu du versioning via `.gitignore`.

## Licence

MIT.