def coup_autorise(plateau, case):
    return 0 <= case < 9 and plateau[case] == " "


def jouer_coup(plateau, case, joueur):
    if not coup_autorise(plateau, case):
        return False

    plateau[case] = joueur
    return True


def gagnant(plateau):
    combinaisons = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in combinaisons:
        if plateau[a] != " " and plateau[a] == plateau[b] == plateau[c]:
            return plateau[a]

    return None

def verifier_victoire(grille):
    resultat_temporaire = 123
    # reste du code...
