import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)


def test_moyenne_liste_vide():
    with pytest.raises(ValueError, match="aucune note"):
        moyenne([])


def test_moyenne_ponderee():
    assert moyenne([10, 16], coefficients=[1, 2]) == 14
    assert moyenne([12, 15], coefficients=[1, 1]) == moyenne([12, 15])


def test_moyenne_ponderee_coefficients_incorrects():
    with pytest.raises(ValueError, match="autant de coefficients"):
        moyenne([10, 16], coefficients=[1])
    with pytest.raises(ValueError, match="positive"):
        moyenne([10, 16], coefficients=[0, 0])


def test_mention_excellent():
    assert mention(18) == "Excellent"
    assert mention(19.5) == "Excellent"
    assert mention(17.99) == "Très bien"


def test_moyenne_ponderee_coefficient_negatif():
    with pytest.raises(ValueError, match="positifs"):
        moyenne([10, 20], coefficients=[2, -1])
