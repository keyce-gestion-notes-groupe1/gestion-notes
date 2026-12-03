"""Classement des étudiants par moyenne."""
from .notes import moyenne


def classer(etudiants, coefficients=None):
    """Renvoie une liste de (rang, nom, moyenne), du meilleur au moins bon.

    En cas d'égalité de moyenne, les noms sont classés par ordre alphabétique.
    Si des coefficients sont donnés, c'est la moyenne pondérée qui est utilisée.
    """
    lignes = [(nom, moyenne(notes, coefficients)) for nom, notes in etudiants.items()]
    lignes.sort(key=lambda ligne: (-ligne[1], ligne[0]))
    return [(rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)]
