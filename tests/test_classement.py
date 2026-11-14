from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_ex_aequo_ordre_alphabetique():
    etudiants = {"Zoe": [14, 14], "Abena": [14, 14], "Carine": [16, 18]}
    assert classer(etudiants) == [
        (1, "Carine", 17.0),
        (2, "Abena", 14.0),
        (3, "Zoe", 14.0),
    ]
