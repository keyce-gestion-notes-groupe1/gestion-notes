# Journal des modifications

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions [SemVer](https://semver.org/lang/fr/).

## [1.2.0] - 2026-12-03

### Ajouté
- Option --coefficients pour classer avec la moyenne pondérée (#58)
- Rang partagé pour les ex aequo : 1, 2, 2, 4 (#57)
- Mini-jeu Git Escape sur le site pour réviser les commandes Git (#59)
- Site du projet adapté aux téléphones (#67)

### Corrigé
- Un coefficient négatif est refusé avec un message clair (#58)
- Les accents des messages de commit restent corrects quand le site est construit sous Windows (#67)

## [1.1.0] - 2026-12-03

### Ajouté
- Export du classement en JSON avec --export fichier.json (#7)
- Triage des issues par un modèle d'IA (Gemini), clé stockée dans les Secrets du dépôt (#16)

### Modifié
- Dependabot ouvre désormais ses mises à jour vers develop (GitFlow) (#50)

## [1.0.1] - 2026-12-01

### Corrigé
- Une note hors de 0 à 20 est refusée avec un message clair, au lieu de fausser la moyenne (#45)

## [1.0.0] - 2026-12-01

### Ajouté
- README : installation sous Windows, Linux et macOS (#9)
- Release automatique avec paquet joint à chaque tag v* (#13)
- Site du projet publié sur GitHub Pages à chaque push sur main (#14)
- Mention « Excellent » à partir de 18 (#4)
- Triage des issues par GitHub Models (#16)
- Statut Admis / Ajourné pour chaque étudiant (#5)
- Statistiques de la promotion : moyenne, médiane, écart type, taux de réussite (#8)
- Option --tri nom|moyenne en ligne de commande (#6)
- Intégration continue : lint, tests sur Python 3.10 et 3.12, vérification des messages de commit (#12, #31)
- Hooks Git partagés : commit-msg et pre-commit (#23)
- Fichiers d'organisation : CONTRIBUTING, modèles d'issue et de PR, CODEOWNERS, Dependabot (#10)
- Moyenne pondérée par des coefficients (#3)

### Corrigé
- Erreur explicite pour un étudiant sans aucune note (#1)
- Ex aequo de nouveau classés par ordre alphabétique ; régression introduite par a311c00, trouvée avec git bisect (#2)
