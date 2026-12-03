import json

import pytest

from gestion_notes.__main__ import main


def test_etudiant_sans_note_ignore(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr()
    assert "Avertissement : Gaston" in sortie.err
    assert "Abena" in sortie.out


def test_admis_ou_ajourne_en_fin_de_ligne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].endswith("Admis")
    assert lignes[1].endswith("Ajourné")


def test_statistiques_apres_le_classement(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out
    assert "Moyenne de la promotion : 10.75" in sortie
    assert "Taux de réussite        : 50.0 %" in sortie


def test_tri_par_nom(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Carine;16\nAbena;12\n", encoding="utf-8")
    main([str(fichier), "--tri", "nom"])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].split()[:2] == ["2", "Abena"]
    assert lignes[1].split()[:2] == ["1", "Carine"]


def test_tri_par_moyenne_par_defaut(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12\nCarine;16\n", encoding="utf-8")
    main([str(fichier)])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].split()[:2] == ["1", "Carine"]


def test_export_json_selon_extension(tmp_path):
    entree = tmp_path / "notes.csv"
    entree.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    sortie = tmp_path / "classement.json"
    main([str(entree), "--export", str(sortie)])
    donnees = json.loads(sortie.read_text(encoding="utf-8"))
    assert [d["nom"] for d in donnees] == ["Abena", "Daouda"]
    assert donnees[0]["mention"] == "Assez bien"


def test_option_coefficients(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;16;10\nBella;10;16\n", encoding="utf-8")
    main([str(fichier), "--coefficients", "1,3"])
    lignes = capsys.readouterr().out.splitlines()
    assert "Bella" in lignes[0] and "14.50" in lignes[0]
    assert "Abena" in lignes[1] and "11.50" in lignes[1]


@pytest.mark.parametrize(
    ("coefficients", "message"),
    [
        ("1,abc", "coefficients invalides"),
        ("1,2,3", "autant de coefficients"),
        ("1,-1", "coefficient"),
    ],
)
def test_option_coefficients_invalides(tmp_path, capsys, coefficients, message):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;16;10\nBella;10;16\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        main([str(fichier), "--coefficients", coefficients])
    assert message in capsys.readouterr().err.lower()
