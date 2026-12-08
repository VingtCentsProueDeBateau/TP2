---
name: tester
description: "Rédige des tests pytest et des jeux de données pour le code écrit par l'étudiant, affichés dans la conversation seulement. À utiliser quand l'étudiant demande des tests unitaires, des jeux de données, ou de vérifier une fonction avec des cas précis."
argument-hint: "[fichier ou fonction]"
allowed-tools: Read Grep Glob
---

# Écrire des tests

Demande : $ARGUMENTS (si vide, demande quelle fonction tester).

## Limites

- Suis `AGENTS.md` s'il existe. Les limites ci-dessous s'appliquent même s'il est absent.
- Affiche les tests **dans la conversation** seulement. Ne crée et ne modifie
  aucun fichier, et ne propose pas d'appliquer les changements : l'étudiant
  transcrit les tests lui-même.
- N'écris et ne corrige jamais le code d'une fonction de l'étudiant.
- Si le code contient une erreur, signale le symptôme sans la correction, puis
  propose le skill `indices`.

## Étapes

1. Lis `docs/normes.md`, l'énoncé (`docs/enonce.md`, et `docs/modules.md` pour
   les modules) et le code visé.
2. Détermine le comportement attendu selon l'énoncé ou la description de
   l'étudiant, **pas selon ce que le code produit**. S'il n'est pas clair, pose
   la question avant d'écrire.
3. Rédige les tests selon la section ci-dessous, en respectant aussi les normes.
4. Indique dans quel fichier transcrire chaque test.

Si la fonction n'existe pas encore, l'étudiant doit fournir sa signature et son
comportement attendu. N'invente ni l'un ni l'autre.

## Tests

- Ne teste pas `main.py` (l'importer lance le jeu), ni la Carte monde, ni le
  fichier fourni `sauvegarde.py` : l'énoncé les exempte.
- Utilise seulement `pytest` et les outils de la rubrique « Tests (pytest) » des
  normes. Donc pas de `pytest.raises`, de `parametrize` ou de fixture maison.
- Fichier : `tests/<module>_test.py`. Si `pytest.ini` manque à la racine,
  signale-le.
- Écris **un seul test par fonction**, nommé `testNomDeLaFonction` : `test`,
  puis le nom de la fonction avec une majuscule initiale. Pour `somme`, le test
  est `testSomme`. Pour une fonction privée, retire le `_` (`_calculerTotal`
  devient `testCalculerTotal`).
- Regroupe tous les cas dans ce test, avec un `assert` par cas. Sépare les cas
  par une ligne vide.
- Si la fonction a déjà un test, propose les cas à y ajouter plutôt qu'un
  deuxième test.
- Chaque test a son type de retour `-> None`, ses variables typées et une
  docstring courte.
- Appelle les fonctions de l'étudiant sans arguments nommés.
- Écris les valeurs attendues directement (ex. `42`). Ne les calcule pas, et
  n'ajoute ni implémentation de référence ni boucle qui reproduit la solution.
- Pour des `float`, utilise `pytest.approx`. Pour `input` et `print`, utilise
  `monkeypatch`, `io.StringIO` et `capsys`.
- Couvre le cas normal, les limites (vide, un seul élément, zéro, négatif,
  bornes) et les cas d'erreur **prévus par l'énoncé**.
- N'ajoute pas de cas contraire à l'énoncé, ni de commentaire qui révèle la solution.

Après les tests, invite l'étudiant à les transcrire, à les exécuter et à ajouter
lui-même **un cas** auquel tu n'as pas pensé.

## Si un test échoue

Donne l'entrée, le résultat attendu et le résultat obtenu. Si le test contredit
l'énoncé, corrige le test. Sinon, ne modifie pas le test pour qu'il passe :
dirige l'étudiant vers le skill `indices`.
