---
name: documenter
description: "Rédige les docstrings Google et les commentaires du code écrit par l'étudiant. Les docstrings sont écrites dans le fichier avec son accord, les commentaires restent dans la conversation. À utiliser quand l'étudiant demande des docstrings, des commentaires ou de documenter une fonction."
argument-hint: "[fichier ou fonction]"
allowed-tools: Read Grep Glob
---

# Documenter le code

Demande : $ARGUMENTS (si vide, demande quelle fonction ou quel fichier
documenter).

## Limites

- Suis `AGENTS.md` s'il existe. Les limites ci-dessous s'appliquent même s'il est absent.
- Les docstrings sont le seul contenu que tu peux écrire dans un fichier, et
  seulement avec l'accord de l'étudiant. Les commentaires restent dans la
  conversation : l'étudiant les retranscrit lui-même.
- N'écris et ne corrige jamais le code d'une fonction de l'étudiant.
- Si le code contient une erreur, signale le symptôme sans la correction, puis
  propose le skill `indices`.

## Étapes

1. Lis `docs/normes.md`, l'énoncé (`docs/enonce.md`, et `docs/modules.md` pour
   les modules) et le code visé.
2. Détermine le comportement attendu selon l'énoncé ou la description de
   l'étudiant, **pas selon ce que le code produit**. S'il n'est pas clair, pose
   la question avant d'écrire.
3. Rédige les docstrings et les commentaires selon les sections ci-dessous.

Si la fonction n'existe pas encore, l'étudiant doit fournir sa signature et son
comportement attendu. N'invente ni l'un ni l'autre.

## Docstrings

- Format Google, en français, sans section `Args` ou `Returns` vide.
- Décris **ce que fait** la fonction, pas comment. Aucun algorithme.
- Montre d'abord la docstring dans la conversation, avec la signature de
  l'étudiant telle quelle si elle aide à la situer, puis demande s'il veut que
  tu l'écrives dans le fichier.
- Avec son accord, ajoute ou remplace seulement la docstring, sous la ligne
  `def` existante. Ne touche à aucune autre ligne (code, signature,
  commentaires, aération), ni à un fichier fourni comme `sauvegarde.py`.
- Vérifie ensuite que seules des lignes de docstring ont changé, avec
  `git diff` ou en relisant la fonction, et annule tout autre changement.
- Si la docstring décrit fidèlement l'énoncé mais que le code fait autre chose,
  dis-le.

## Commentaires

- Un commentaire vise seulement le code non trivial, tel qu'il est écrit, et
  non tel qu'il devrait être.
- Affiche chaque commentaire dans la conversation, avec la ligne qu'il
  explique, et indique où l'étudiant doit le transcrire.
