"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention, moyenne
from .stats import ecart, mediane, taux_reussite


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER",
                        help="exporter le classement (JSON si FICHIER finit par .json, sinon CSV)")
    parser.add_argument("--tri", choices=["nom", "moyenne"], default="moyenne",
                        help="ordre d'affichage : par nom ou par moyenne (par défaut)")
    parser.add_argument("--coefficients", metavar="C1,C2,...",
                        help="coefficients des notes, ex. 1,2,1 (moyenne pondérée)")
    args = parser.parse_args(argv)

    try:
        etudiants = lire_csv(args.fichier)
    except ValueError as erreur:
        parser.error(str(erreur))
    for nom in [nom for nom, notes in etudiants.items() if not notes]:
        print(f"Avertissement : {nom} n'a aucune note, ignoré du classement.", file=sys.stderr)
        del etudiants[nom]

    coefficients = None
    if args.coefficients:
        try:
            coefficients = [float(c) for c in args.coefficients.split(",")]
        except ValueError:
            parser.error(f"Coefficients invalides : {args.coefficients} (exemple : 1,2,1)")
    try:
        lignes = classer(etudiants, coefficients)
    except ValueError as erreur:
        parser.error(str(erreur))
    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1])
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<10}  {statut}")

    moyennes = [moy for _, _, moy in lignes]
    if moyennes:
        print()
        print(f"Moyenne de la promotion : {moyenne(moyennes):.2f}")
        print(f"Médiane                 : {mediane(moyennes):.2f}")
        print(f"Écart                   : {ecart(moyennes):.2f}")
        print(f"Taux de réussite        : {taux_reussite(moyennes):.1f} %")

    if args.export:
        if args.export.lower().endswith(".json"):
            exporter_json(lignes, args.export)
        else:
            exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")


if __name__ == "__main__":
    main()
