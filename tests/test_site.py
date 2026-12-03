import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def test_le_site_contient_le_jeu():
    subprocess.run([sys.executable, "outils/construire_site.py"], cwd=RACINE, check=True)
    assert (RACINE / "_site" / "jeu" / "index.html").is_file()
