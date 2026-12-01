# Contribuer à gestion-notes

## Branches (GitFlow)

- main : versions publiées uniquement (tags vX.Y.Z).

- develop : branche d'intégration.

- feature/<numéro>-<sujet> : une fonctionnalité, créée depuis develop.

- fix/<numéro>-<sujet> : une correction, créée depuis develop.

- release/<version> : préparation d'une version, créée depuis develop.

- hotfix/<version> : correction en production, créée depuis main.

Personne ne pousse directement sur main ni sur develop.

Pas de git push --force sur une branche partagée.

## Messages de commit (Conventional Commits)

Format : type(portée): description

Types autorisés : feat, fix, docs, style, refactor, test, chore, ci, build, perf, revert.

Exemples :

- feat(notes): moyenne pondérée

- fix(classement): ordre alphabétique des ex aequo

- docs(readme): installation sous Windows

Un commit = une modification logique.

## Pull requests

1. Nettoyer la branche avant la revue : git rebase -i develop

2. Ouvrir la pull request vers develop avec "Closes #<numéro>" dans la description.

3. Signaler dans la description si un outil d'IA a été utilisé.

4. Au moins une approbation d'un autre membre et la CI verte avant la fusion.

5. Supprimer la branche après la fusion.

## Revue

- Relire le code et lancer les tests en local si besoin.

- Laisser de vrais commentaires (question, suggestion, problème repéré).

## Hooks partagés

Activer les hooks une fois après le clonage :

&#x20;   git config core.hooksPath .githooks

## Tests

&#x20;   pip install -e ".[dev]"

&#x20;   pytest

&#x20;   ruff check .

## Identité

Chaque membre commite avec son propre compte GitHub (git config user.email).

À deux sur une machine : ajouter "Co-authored-by: Nom <email>" à la fin du message.

## Intégration continue

Chaque pull request vers develop ou main lance le workflow .github/workflows/ci.yml :
- tests : ruff check . et pytest
- commits : vérification que chaque message de commit suit Conventional Commits

Ces deux checks sont obligatoires : une PR ne peut pas être fusionnée tant qu'ils ne sont pas verts.

## Secrets et fichiers .env

Ne jamais committer de secret. Le hook pre-commit refuse les fichiers .env et .env.* ; seul .env.example est autorisé : il liste les variables attendues, avec des valeurs factices.
