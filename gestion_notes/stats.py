"""Statistiques simples sur une liste de notes."""

from .notes import admis


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def taux_reussite(moyennes):
    """Part des admis (moyenne d'au moins 10), en pourcentage arrondi à 0,1."""
    if not moyennes:
        raise ValueError("Impossible de calculer un taux de réussite : aucune moyenne")
    nb_admis = sum(1 for m in moyennes if admis(m))
    return round(100 * nb_admis / len(moyennes), 1)
