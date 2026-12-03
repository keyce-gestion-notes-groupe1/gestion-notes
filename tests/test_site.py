import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def test_le_site_contient_le_jeu():
    subprocess.run([sys.executable, "outils/construire_site.py"], cwd=RACINE, check=True)
    assert (RACINE / "_site" / "jeu" / "index.html").is_file()


def test_le_site_est_adapte_au_mobile():
    subprocess.run([sys.executable, "outils/construire_site.py"], cwd=RACINE, check=True)
    page = (RACINE / "_site" / "index.html").read_text(encoding="utf-8")
    style = (RACINE / "_site" / "style.css").read_text(encoding="utf-8")
    assert 'name="viewport"' in page
    assert '<div class="tableau">' in page
    assert "@media (max-width: 600px)" in style


def test_les_accents_des_commits_sont_corrects():
    subprocess.run([sys.executable, "outils/construire_site.py"], cwd=RACINE, check=True)
    page = (RACINE / "_site" / "index.html").read_text(encoding="utf-8")
    assert "Ã" not in page
