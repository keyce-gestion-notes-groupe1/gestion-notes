"""Classement des étudiants par moyenne."""
from .notes import moyenne


def classer(etudiants):
    """Renvoie une liste de (rang, nom, moyenne), du meilleur au moins bon.

    En cas d'égalité de moyenne, les noms sont classés par ordre alphabétique
    et partagent le même rang ; le rang suivant est sauté (1, 2, 2, 4).
    """
    lignes = [(nom, moyenne(notes)) for nom, notes in etudiants.items()]
    lignes.sort(key=lambda ligne: (-ligne[1], ligne[0]))
    resultat = []
    for position, (nom, moy) in enumerate(lignes, start=1):
        if resultat and moy == resultat[-1][2]:
            rang = resultat[-1][0]
        else:
            rang = position
        resultat.append((rang, nom, moy))
    return resultat
