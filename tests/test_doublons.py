import pytest

from gestion_notes.lecture import DoublonError, lire_csv


def test_doublon_refuse(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nBob;10;11\nAbena;15;16\n", encoding="utf-8")
    with pytest.raises(DoublonError):
        lire_csv(fichier)


def test_sans_doublon_accepte(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nBob;10;11\n", encoding="utf-8")
    assert set(lire_csv(fichier)) == {"Abena", "Bob"}
