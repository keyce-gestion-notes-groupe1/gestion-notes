import pytest

from gestion_notes.lecture import lire_csv


def test_lecture(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("# nom;notes\nAbena;12;14,5\nBella;10\n", encoding="utf-8")
    assert lire_csv(fichier) == {"Abena": [12.0, 14.5], "Bella": [10.0]}


def test_note_hors_bornes_refusee(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;25;14;13\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Abena"):
        lire_csv(fichier)
    fichier.write_text("Bella;-1;12\n", encoding="utf-8")
    with pytest.raises(ValueError, match="entre 0 et 20"):
        lire_csv(fichier)
