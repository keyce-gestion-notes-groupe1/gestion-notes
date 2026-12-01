# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

Projet réalisé en équipe dans le cadre du TP final « Versionning avec Git et GitHub » (Bachelor 3, KEYCE).

- Site du projet : https://keyce-gestion-notes-groupe1.github.io/gestion-notes/
- Wiki : https://github.com/keyce-gestion-notes-groupe1/gestion-notes/wiki
- Règles de contribution : [CONTRIBUTING.md](CONTRIBUTING.md)

## Prérequis

- Python 3.10 ou plus récent
- Git

## Installation

Commun à tous les systèmes :

```bash
git clone https://github.com/keyce-gestion-notes-groupe1/gestion-notes.git
cd gestion-notes
python -m venv .venv
```

Activer l'environnement virtuel :

| Système | Commande |
|---|---|
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Windows (Invite de commandes) | `.venv\Scripts\activate.bat` |
| Windows (Git Bash, MSYS2) | `source .venv/Scripts/activate` |
| Linux | `source .venv/bin/activate` |
| macOS | `source .venv/bin/activate` |

Sous Linux et macOS, utilisez `python3` à la place de `python` si `python` n'existe pas.
Sous PowerShell, si l'activation est bloquée : `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

Puis installer le projet et activer les hooks Git de l'équipe :

```bash
pip install -e ".[dev]"
git config core.hooksPath .githooks
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --tri nom
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

Mentions : Ajourné (< 10), Passable, Assez bien, Bien, Très bien, Excellent (≥ 18).

## Tests

```bash
pytest
ruff check .
```

La CI relance ces vérifications sur Python 3.10 et 3.12 à chaque pull request.

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |
| `.githooks/` | hooks partagés : format des commits, refus des secrets |
| `.github/` | CI, modèles d'issue et de PR, CODEOWNERS, Dependabot |

## Équipe

Voir [EQUIPE.md](EQUIPE.md).
