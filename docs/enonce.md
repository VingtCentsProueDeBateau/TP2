# TP2 – RPG modulaire

À remettre avant 12h00 le 15 décembre 2026, seul ou en équipe de 2 ou 3.

## Objectif

Un jeu de rôle (RPG) en console : le joueur crée un héros et l'amène vers un objectif de votre choix (vaincre le boss, trouver le trésor, terminer 3 quêtes, etc.). La partie se termine par une victoire ou une défaite, affiche un résumé, puis le joueur peut recommencer sans fermer le programme.

L'univers est libre, dans le respect des règles du cégep : pas d'intimidation, pas de propos à caractère sexuel, pas de violence graphique. Les affrontements restent sobres (« Slime perd 4 PV », sans description de blessures).

## Choix des modules

Le jeu combine trois modules obligatoires (Menu et boucle de partie, Héros et Combat, pour 5 points) et des modules au choix. Leurs fonctions sont décrites dans [modules.md](modules.md) : celles de Menu et boucle de partie et de Héros sont imposées, les autres sont des suggestions.

| Formule | Modules obligatoires | Modules au choix (minimum) | Total | Par membre |
| --- | --- | --- | --- | --- |
| Individuel | 5 | 3 | 8 | 8 |
| Équipe de 2 | 5 | 8 | 13 | 6 ou 7 |
| Équipe de 3 | 5 | 15 | 20 | 6 ou 7 |

| Module | Points | Prérequis | Notion | Fichier |
| --- | --- | --- | --- | --- |
| Menu et boucle de partie (obligatoire) | 2 | — | fouille séquentielle | — |
| Héros (obligatoire) | 1 | — | expression régulière | — |
| Combat (obligatoire) | 2 | — | dictionnaire (monstre et boss) | — |
| Carte monde | 5 (déconseillée en individuel) | — | tableau 2D (numpy) | oui |
| Quêtes | 3 | Bestiaire pour les quêtes de combat | liste de dictionnaires | — |
| Boutique | 2 | Inventaire | liste de tuples | — |
| Personnages non joueurs (PNJ) | 2 | — | dictionnaire de listes de tuples | oui |
| Tableau d'honneur | 2 | — | liste de tuples, tri | oui |
| Bestiaire | 1 | — | liste de dictionnaires | — |
| Inventaire | 1 | — | dictionnaire | — |
| Progression | 1 | Bestiaire | — | — |
| Classes de personnage | 1 | — | `match` | — |
| Événements aléatoires | 1 | — | `match` | — |
| Module personnalisé | fixé par l'enseignant | approbation requise | selon le module | — |

Exemples de modules au choix en individuel :

- Bestiaire (1) + Progression (1) + Classes de personnage (1) = 3
- Bestiaire (1) + PNJ (2) = 3
- Bestiaire (1) + Inventaire (1) + Événements aléatoires (1) = 3

En équipe, chaque module, obligatoire ou au choix, est attribué à un seul membre dans le `README.md`. L'écart entre les membres est d'au plus 1 point, et la répartition se reflète dans les commits de chacun.

Exemple en équipe de 3 (20 points) :

| Membre | Modules obligatoires | Modules au choix | Points |
| --- | --- | --- | --- |
| A | Menu et boucle de partie (2) | Quêtes (3) + Progression (1) + Classes de personnage (1) | 7 |
| B | Héros (1) + Combat (2) | Bestiaire (1) + Tableau d'honneur (2) + Événements aléatoires (1) | 7 |
| C | — | Carte monde (5) + Inventaire (1) | 6 |

Vous pouvez dépasser le minimum, mais seuls les modules annoncés dans le `README.md` sont corrigés, même incomplets.

## Données du jeu

Les données sont regroupées dans deux dictionnaires, créés dans `main.py` et passés aux fonctions qui en ont besoin.

**`partie`** contient ce qui change pendant la partie et qui est sauvegardé. Chaque section est un dictionnaire de `int`, de `bool` ou de `str` (jamais de liste). Ses types `Heros` et `Partie` (`TypedDict`) sont fournis dans `src/lib/types.py` : complétez-les avec les clés et les sections de vos modules.

```py
partie = {
    "heros": {"nom": "Link", "pv": 20, "pvMax": 20, "attaque": 5, "defense": 1, "or": 0, ...},
    "stats": {"monstresVaincus": 0, "bossVaincu": False, ...},
    "inventaire": {...},   # seulement avec le module Inventaire
    "quete": {...},        # seulement avec le module Quêtes
}
```

**`ressources`** contient les données lues de fichiers au début de la partie, jamais sauvegardées. Les autres données fixes (monstres, quêtes, articles) sont des listes privées de leur module.

```py
ressources = {
    "pnjs": {...},       # PNJ
    "carte": ...,        # Carte monde (tableau numpy)
}
```

Le fichier fourni `sauvegarde.py` ne doit pas être modifié :

- `sauvegarder(partie, "donnees/sauvegarde.txt")` écrit chaque valeur sur sa propre ligne, au format `section.cle=valeur` (ex. `heros.pv=12`);
- `charger("donnees/sauvegarde.txt")` retourne la partie lue, ou une partie vide si le fichier n'existe pas : vérifiez-le avec `if partie:` avant de l'utiliser.

## Exigences du jeu

- **Fin de partie :** victoire (objectif atteint) ou défaite (PV à 0 ou autre condition de votre choix). Le jeu affiche le résultat et un résumé (statistiques du héros et au moins une autre donnée : monstres vaincus, objets récoltés, quêtes terminées, etc.), puis demande s'il faut recommencer (`o`, `O`, `n` ou `N`) : oui retourne au menu principal, non ferme le jeu.
- **Validation :** aucune saisie, touche ou fichier absent ou mal formé ne provoque d'exception. Les menus acceptent les minuscules et les majuscules, et un choix invalide affiche un message, puis repose la question.
- **Rétroaction :** chaque action a une rétroaction claire. Un événement positif (coup réussi, objet obtenu, quête terminée) s'affiche en bleu, un événement négatif ou une erreur (dégâts subis, saisie invalide, or insuffisant) en rouge.

```py
# Constantes déclarées globales (couleurs.py):
ANSI_RESET: str = "\u001B[0m"
ANSI_RED: str = "\u001B[31m"
ANSI_BLUE: str = "\u001B[34m"
```

- **Bibliothèque [blessed](https://blessed.readthedocs.io) :** seule bibliothèque externe permise, optionnelle, mais **obligatoire avec la Carte monde**. Ses couleurs (`TERM.red`, `TERM.blue`) peuvent remplacer les constantes ANSI, avec la même logique, et l'objet `Terminal` peut être déclaré global dans `couleurs.py`.

## Structure du projet

La racine de `src/` contient seulement `main.py`, qui lance le jeu. Chaque module est dans son propre fichier dans `src/lib/`, importé avec `from lib import combat` (ou `import lib.combat`), et testé dans `tests/<module>_test.py`. Un module non choisi n'a pas de fichier. Lancez le jeu à partir du dossier du projet (`python src/main.py`), pour que les chemins `donnees/...` fonctionnent.

```
tp2/
├── src/
│   ├── main.py            # seul fichier à la racine : lance le jeu (menu principal, boucle de partie, fin de partie)
│   └── lib/
│       ├── menu.py        # obligatoire : indiceDans, demanderChoix, messages
│       ├── heros.py       # obligatoire : validerNom, demanderNom, creerHeros, afficherHeros
│       ├── combat.py      # obligatoire : combat et boss
│       ├── sauvegarde.py  # fourni : sauvegarder, charger
│       ├── types.py       # fourni, à compléter : Heros, Partie
│       ├── couleurs.py    # constantes ANSI (et Terminal de blessed)
│       ├── bestiaire.py   # un fichier par module choisi
│       └── carte.py
├── tests/
│   ├── menu_test.py   # un fichier de tests par module
│   ├── heros_test.py
│   └── combat_test.py
├── donnees/           # carte.txt, pnj.txt, sauvegarde.txt, honneur.txt
├── pytest.ini         # fourni
└── README.md          # nom de chaque membre et ses modules (en équipe, y compris les modules obligatoires)
```

## Travail d'équipe

- **Fichiers partagés :** `main.py`, `types.py`, `couleurs.py` et le `README.md` sont modifiés par toute l'équipe. Pour éviter les conflits Git, modifiez-les de préférence en classe, une seule personne à la fois : faites `git pull` avant, puis `commit` et `push` tout de suite après. Si un conflit arrive quand même, le skill `git` de Claude peut vous guider pour le résoudre.
- **Fichier de lancement personnel :** pour tester vos modules sans nuire aux autres, surtout en début de projet, créez votre propre fichier de lancement à la racine de `src/`, par exemple `src/main_phil.py`. Retirez-le avant la remise : seul `main.py` doit rester à la racine de `src/`.

## Aide de l'IA

Claude Code peut vous aider sans écrire votre code à votre place : indices, estimation de la note, tests, docstrings et Git. Les outils disponibles sont décrits dans [skills.md](skills.md).

## Spécifications

- Toute instruction non vue en classe (break, continue, plus de 1 return dans une fonction, etc.) est retirée du code lors de la correction.
- Aucune variable globale utilisée dans une fonction, sauf les couleurs (et l'objet `Terminal` de blessed).
- Toutes les fonctions sont typées, commentées avec des docstrings, utilisées dans le résultat final et testées avec pytest (sauf celles de `main.py`, de la Carte monde et du fichier fourni `sauvegarde.py`).
- Le code respecte les [normes de programmation du département](https://cours.techinfojoliette.ca/docs/normes/Programmation/Python) et utilise les bonnes instructions selon le cas (foreach, for ou while; if ou match; etc.).

## Remise et correction

- Remise sur le répertoire Git suivant : https://classroom50.org/Cegep-Joliette-Phil/prog-1-2026/assignments/tp2/accept. Aucune autre méthode n'est acceptée, et les fichiers compressés sont refusés. Le dépôt contient seulement les fichiers du TP2 et respecte les normes vues en classe.
- En équipe, un seul dépôt par équipe, et chaque membre fait ses propres commits. Les commits servent à évaluer la contribution de chacun : la note individuelle peut varier selon ce qu'ils montrent.
- En cas de retard, avertissez-moi. Sinon, je télécharge les projets au moment de la remise.
- La grille de correction est dans [bareme.md](bareme.md), et la grille remplie sera sur Moodle. Chaque module, obligatoire ou annoncé, est corrigé séparément, au prorata de ses points.
