import random
import unicodedata
import re

from database import enregistrer_surnom


# =====================================================
# 1. DICTIONNAIRE DES THEMES
# =====================================================

THEMES = {

    "amour": [
        "boo", "love", "baby", "cheri", "chouchou",
        "coeur", "ange", "darling", "sweet",
        "mon tresor", "mon amour", "bebe",
        "princesse", "prince", "ma perle", "bonheur"
    ],

    "amitie": [
        "best", "bestie", "buddy", "friend", "star",
        "champion", "sunshine", "complice", "pote",
        "legend", "boss", "genie"
    ],

    "fraternite": [
        "bro", "sis", "frero", "soeur", "fam",
        "blood", "king", "queen", "soldat", "champ"
    ],

    "famille": [
        "fam", "family", "tonton", "tata", "cousin",
        "cousine", "frero", "sis", "tresor"
    ],

    "admiration": [
        "star", "legend", "genie", "boss", "master",
        "hero", "champion", "diamant", "elite"
    ],

    "complicite": [
        "partner", "duo", "soul", "twin", "secret",
        "magic", "joker", "complice"
    ],

    "encouragement": [
        "champion", "winner", "warrior", "boss",
        "fighter", "lion", "queen", "king"
    ],

    "humour": [
        "clown", "joker", "zinzin", "farceur",
        "comique", "fou", "dingue"
    ],

    "neutre": [
        "star", "sun", "moon", "sky", "dream",
        "diamond", "flash", "pixel"
    ]
}


# =====================================================
# 2. SYNONYMES
# =====================================================

SYNONYMES = {
    "love": "amour",
    "romance": "amour",
    "romantique": "amour",
    "ami": "amitie",
    "amis": "amitie",
    "amical": "amitie",
    "frere": "fraternite",
    "soeur": "fraternite",
    "complice": "complicite",
    "motivation": "encouragement",
    "respect": "admiration"
}


# =====================================================
# 3. NORMALISATION DES TEXTES
# =====================================================

def normaliser(texte):

    texte = texte.lower().strip()

    texte = unicodedata.normalize("NFD", texte)

    return "".join(
        caractere
        for caractere in texte
        if unicodedata.category(caractere) != "Mn"
    )


# =====================================================
# 4. EXTRACTION DES FRAGMENTS DES PRENOMS
# =====================================================

def choisir_fragment(mot):

    mot = normaliser(mot)

    lettres = "".join(c for c in mot if c.isalpha())

    if len(lettres) <= 2:
        return lettres

    longueur = random.choice([2, 3])

    longueur = min(longueur, len(lettres))

    debut = random.randint(0, len(lettres) - longueur)

    return lettres[debut:debut + longueur]


# =====================================================
# 5. EVALUATION DE LA QUALITE DES SURNOMS
# =====================================================

def evaluer_surnom(surnom):

    nom = normaliser(surnom)

    lettres = "".join(c for c in nom if c.isalpha())

    if not lettres:
        return 0

    score = 0

    # A. Longueur : 20 points

    longueur = len(lettres)

    if 4 <= longueur <= 10:
        score += 20

    elif 3 <= longueur <= 13:
        score += 14

    else:
        score += 5

    # B. Equilibre voyelles / consonnes : 25 points

    voyelles = "aeiouy"

    nombre_voyelles = sum(
        1 for c in lettres if c in voyelles
    )

    ratio = nombre_voyelles / longueur

    if 0.35 <= ratio <= 0.60:
        score += 25

    elif 0.25 <= ratio <= 0.70:
        score += 18

    else:
        score += 8

    # C. Facilité de prononciation : 20 points

    groupes_consonnes = re.findall(
        r"[bcdfghjklmnpqrstvwxz]+",
        lettres
    )

    consonne_max = max(
        (len(groupe) for groupe in groupes_consonnes),
        default=0
    )

    if consonne_max <= 2:
        score += 20

    elif consonne_max <= 3:
        score += 14

    else:
        score += 5

    # D. Répétition des lettres : 15 points

    if re.search(r"(.)\1{2,}", lettres):
        score += 0

    elif re.search(r"(.)\1", lettres):
        score += 8

    else:
        score += 15

    # E. Structure des syllabes : 20 points

    syllabes = re.findall(r"[aeiouy]+", lettres)

    nombre_syllabes = len(syllabes)

    if 2 <= nombre_syllabes <= 4:
        score += 20

    elif nombre_syllabes == 1 or nombre_syllabes == 5:
        score += 12

    else:
        score += 5

    return score


# =====================================================
# 6. GENERATION DES SURNOMS
# =====================================================

def surnom(mot1, mot2, theme):

    theme = normaliser(theme)

    # Reconnaissance des synonymes

    theme = SYNONYMES.get(theme, theme)

    # Sélection du thème

    liste_themes = THEMES.get(theme, THEMES["neutre"])

    if theme not in THEMES:
        print("Thème non reconnu : utilisation du thème neutre.")

    propositions = set()

    # Génération de 100 séries de combinaisons

    for _ in range(100):

        mot_theme = random.choice(liste_themes)

        # Suppression des espaces du terme choisi

        mot_theme = normaliser(mot_theme).replace(" ", "")

        fragment1 = choisir_fragment(mot1)
        fragment2 = choisir_fragment(mot2)

        # Différentes méthodes de construction

        combinaisons = [

            fragment1 + fragment2,

            fragment1 + mot_theme,

            mot_theme + fragment2,

            fragment1 + mot_theme + fragment2,

            mot_theme + fragment1 + fragment2,

            fragment2 + fragment1,

            fragment2 + mot_theme + fragment1

        ]

        for combinaison in combinaisons:

            propositions.add(combinaison.lower())

    # =================================================
    # 7. CLASSEMENT DES PROPOSITIONS
    # =================================================

    classements = []

    for proposition in propositions:

        note = evaluer_surnom(proposition)

        if note >= 50:

            classements.append(
                (proposition, note)
            )

    # Classement décroissant

    classements.sort(
        key=lambda element: element[1],
        reverse=True
    )

    # Si trop peu de propositions passent le filtre,
    # on complète avec les meilleures restantes.

    if len(classements) < 5:

        toutes_notes = [
            (p, evaluer_surnom(p))
            for p in propositions
            if p not in [nom for nom, note in classements]
        ]

        toutes_notes.sort(
            key=lambda element: element[1],
            reverse=True
        )

        classements.extend(
            toutes_notes[:5 - len(classements)]
        )

    # Sélection des cinq meilleures propositions

    meilleures_propositions = classements[:5]

    return meilleures_propositions


# =====================================================
# 8. PROGRAMME PRINCIPAL
# =====================================================

def main():

    print("\n====================================")
    print("       NICKNAME GENERATOR AI")
    print("====================================\n")

    mot1 = input("Entrez le premier prénom : ").strip()

    mot2 = input("Entrez le deuxième prénom : ").strip()

    theme = input(
        "\nQuel est votre thème ? "
        "(amour, amitié, fraternité, famille, "
        "admiration, complicité, encouragement, humour...) : "
    ).strip()

    # Vérification des entrées

    if not mot1 or not mot2:

        print("\nErreur : les deux prénoms sont obligatoires.")
        return

    elif not any(c.isalpha() for c in mot1) or not any(c.isalpha() for c in mot2):

        print("\nErreur : les prénoms doivent contenir des lettres.")
        return

    # Génération

    resultats = surnom(mot1, mot2, theme)

    if not resultats:

        print("\nAucun surnom n'a pu être généré.")
        return

    # Affichage des propositions

    print("\n====================================")
    print("       MEILLEURS SURNOMS")
    print("====================================\n")

    for i, (proposition, note) in enumerate(resultats, start=1):

        print(
            f"{i}. {proposition} "
            f"| Qualité linguistique : {note}/100"
        )

    # Choix du surnom préféré

    choix = input(
        "\nEntrez le numéro de votre surnom préféré "
        "(Entrée pour ignorer) : "
    ).strip()

    preference = None

    if choix:

        if choix.isdigit() and 1 <= int(choix) <= len(resultats):

            preference = resultats[int(choix) - 1][0]

        else:

            print("Choix invalide : aucune préférence enregistrée.")

    # Proposition personnelle

    correction = input(
        "\nProposez un surnom que vous trouvez plus adapté "
        "(Entrée pour ignorer) : "
    ).strip()

    # Extraction des surnoms sans leurs notes

    liste_surnoms = [
        nom for nom, note in resultats
    ]

    # Enregistrement dans SQLite

    enregistrer_surnom(
        mot1,
        mot2,
        theme,
        liste_surnoms,
        preference,
        correction,
        "combinaison"
    )

    print("\n====================================")
    print("Merci pour votre contribution !")
    print("====================================")


# =====================================================
# 9. EXECUTION
# =====================================================

if __name__ == "__main__":
    main()
