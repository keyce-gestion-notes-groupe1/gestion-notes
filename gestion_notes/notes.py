"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Moyenne sur 20 d'une liste de notes, pondérée si des coefficients sont donnés.

    Sans coefficients, c'est la moyenne arithmétique.
    Lève ValueError si la liste est vide ou si les coefficients ne correspondent pas aux notes.
    """
    if not notes:
        raise ValueError("Impossible de calculer une moyenne : aucune note")
    if coefficients is None:
        return round(sum(notes) / len(notes), 2)
    if len(coefficients) != len(notes):
        raise ValueError("Il faut autant de coefficients que de notes")
    if any(c < 0 for c in coefficients):
        raise ValueError("Les coefficients doivent être positifs")
    if sum(coefficients) <= 0:
        raise ValueError("La somme des coefficients doit être positive")
    total = sum(note * coef for note, coef in zip(notes, coefficients, strict=True))
    return round(total / sum(coefficients), 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m < 18:
        return "Très bien"
    return "Excellent"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10
