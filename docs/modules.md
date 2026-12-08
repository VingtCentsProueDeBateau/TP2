# TP2 – Modules

Les règles générales sont dans l'[énoncé](enonce.md). Les fonctions de Menu et boucle de partie et de Héros sont imposées. Les autres sont des **suggestions** : vous pouvez les modifier, tant que chaque fonction a une seule responsabilité et que le comportement et la structure de données du module sont respectés.

- Chaque module choisi est accessible pendant la partie, et toutes ses fonctions sont utilisées.
- Les tests et les clés des dictionnaires sont des exemples à adapter, mais toutes les entrées d'une même liste ont les mêmes clés.
- En équipe, ne changez pas une fonction appelée par un coéquipier sans entente.
- Pour un module non choisi, retirez ses appels et ses `import`.
- Évitez les importations circulaires (deux modules qui s'importent l'un l'autre) : le programme planterait. Passez plutôt par la boucle de partie.

## Menu et boucle de partie (2 points, obligatoire)

`main.py` contient le menu principal, la boucle de partie et la fin de partie (avec l'option de rejouer). `menu.py` contient les fonctions réutilisées par tous les modules. Cette partie doit fonctionner seule, peu importe les modules ajoutés.

```
=== Nom de votre jeu ===
1. Nouvelle partie
2. Charger une partie
3. Tableau d'honneur      (seulement avec le module Tableau d'honneur)
4. Quitter
-> Votre choix:
```

- `indiceDans` : fouille séquentielle. Retourne l'indice de la première case de la liste qui contient la valeur reçue, ou `-1` si elle n'y est pas, sans `in`, `index` ni autre fonction de recherche. Tests : `['1', '2', '3']` et `'2'` donnent `1`; `['o', 'n']` et `'z'` donnent `-1`; `[]` et `'a'` donnent `-1`.
- `demanderChoix` : affiche une question et la repose tant que la réponse n'est pas un choix valide, majuscules et minuscules acceptées. Valide avec `indiceDans` (pas de `in`) et retourne le choix en minuscule. Réutilisée par tous les menus du jeu. Tests : avec `"Rejouer? (o/n)"` et `['o', 'n']`, les saisies `z` puis `O` donnent `'o'`; avec `"Votre choix:"` et `['1', '2', '3']`, les saisies `4`, `abc`, rien, puis `2` donnent `'2'`.
- `afficherSucces` et `afficherErreur` : affichent un message en bleu (positif) ou en rouge (négatif), puis remettent la couleur normale.

### Boucle de partie

Elle peut être écrite directement dans `main.py`, ou dans une fonction `jouerPartie` de `main.py` (pas de `menu.py`, importé par tous les modules : ce serait une importation circulaire). `jouerPartie` reçoit `partie`, `ressources` (seulement si vos modules en ont besoin, comme les PNJ ou la Carte) et le fichier de sauvegarde, et retourne `"victoire"`, `"defaite"` ou `"abandon"`. La boucle répète le menu d'actions, qui affiche seulement les actions de vos modules :

```
=== Que voulez-vous faire? ===
1. Explorer                (Bestiaire, Événements ou Quêtes)
2. Explorer la carte       (Carte monde)
3. Inventaire              (Inventaire)
4. Boutique                (Boutique)
5. Parler à un PNJ         (PNJ)
6. Consulter le bestiaire  (Bestiaire)
7. Affronter le boss
8. Voir le héros
9. Sauvegarder
10. Quitter la partie
```

- « Explorer » tire au hasard, selon vos modules, un combat contre un monstre du Bestiaire, un événement ou une zone de récolte.
- La boucle transmet les résultats d'un module à l'autre : après un combat gagné, elle donne l'XP (Progression) et fait avancer la quête (Quêtes). Après chaque action, elle vérifie si la quête est terminée (`terminerQuete`).
- « Explorer la carte » appelle `explorer` (Carte monde). En quittant la carte, le joueur revient à ce menu : l'équipe peut donc jouer et tester les autres modules même si la carte n'est pas terminée.
- Après un abandon, la suite est à votre choix : retour au menu principal, résumé de la partie ou question pour rejouer.

`main.py` ne peut pas être testé avec pytest : l'importer dans un test lance le jeu. `jouerPartie` n'a donc pas de test, mais doit respecter ce comportement : « Quitter la partie » retourne `"abandon"`; des PV à 0 après une action retournent `"defaite"`; une victoire ou une défaite sur la carte termine aussi la partie.

## Héros (1 point, obligatoire)

Fichier `heros.py`.

- `validerNom` : retourne vrai si le nom respecte l'expression régulière : de 3 à 15 caractères, commence par une lettre, contient seulement des lettres sans accent, des espaces ou des traits d'union. Tests : `"Link"` et `"Jean-Guy"` donnent `True`; `"Li"`, `"R2D2"`, `"-Zelda"` et `""` donnent `False`.
- `demanderNom` : demande le nom du héros jusqu'à ce que `validerNom` l'accepte, avec un message d'erreur clair à chaque refus.
- `creerHeros` : reçoit un nom et retourne un nouveau héros avec les valeurs de départ de votre jeu. Il contient au minimum `nom`, `pv`, `pvMax`, ainsi que `attaque`, `defense` et `or`, utilisées par le Combat. Chaque module au choix ajoute ses clés (`xp`, `niveau`, `ligne`, etc.). Test : avec `"Link"`, donne par exemple `{'nom': 'Link', 'pv': 20, 'pvMax': 20, 'attaque': 5, 'defense': 1, 'or': 0}` (plus les clés de vos modules).
- `afficherHeros` : affiche les informations du héros, une par ligne. Test : avec `{'nom': 'Link', 'pv': 12, 'pvMax': 20, 'attaque': 5, 'defense': 1, 'or': 0}`, affiche le nom, `PV: 12/20`, l'attaque, la défense et l'or.

## Combat (2 points, obligatoire)

Affrontement au tour par tour : le joueur attaque ou fuit, puis le monstre riposte s'il a encore des PV. Avec l'Inventaire, le joueur peut aussi boire une potion (comme action à chaque tour, ou automatiquement sous un seuil de PV, au choix), et les bonus d'équipement s'ajoutent à l'attaque et à la défense du héros.

Un monstre est un dictionnaire, par exemple `{'nom': 'Slime', 'pv': 8, 'attaque': 3, 'defense': 0, 'xp': 5, 'or': 2}`. Le boss est une constante privée de ce module (ex. `_BOSS`) : le vaincre est la condition de victoire de l'exemple, et c'est le seul monstre du jeu sans le Bestiaire. Comme un combat modifie les PV du monstre, il se fait toujours sur une **copie**.

- `copierMonstre` : retourne une copie du monstre reçu, sans la méthode `copy` (non vue en classe). Le Bestiaire la réutilise. Test : modifier les PV de la copie ne change pas le monstre d'origine.
- `monstreBoss` : retourne une copie du boss, avec `copierMonstre`. Test : après un combat contre le boss, un nouvel appel retourne un boss avec tous ses PV.
- `calculerDegats` : reçoit une attaque et une défense. Tire un nombre aléatoire entre 1 et l'attaque, soustrait la défense et retourne le résultat, minimum 1. Tests : avec `5` et `2`, sur plusieurs appels, on obtient `1`, `2` et `3`, jamais plus; avec `2` et `5`, toujours `1`.
- `afficherCombat` : affiche le nom et les PV du héros et du monstre. Test : `Link 12/20 PV   vs   Slime 8 PV`
- `combattre` : reçoit le héros et le monstre (et l'inventaire, avec ce module). Joue les tours jusqu'à la fin et retourne vrai si le héros gagne. Chaque tour affiche qui frappe, les dégâts et les PV restants (bleu pour le héros, rouge pour le monstre). Tests : un héros très fort gagne; un héros à 1 PV contre le boss perd; la fuite retourne `False` sans planter.
- `lancerCombat` : reçoit `partie` et le monstre, et appelle `combattre` avec le héros (et l'inventaire, avec ce module). En cas de victoire, donne l'or du monstre au héros et met à jour les statistiques (`monstresVaincus`, `bossVaincu`). Retourne vrai si le héros gagne, pour que la boucle de partie ou la Carte donne les autres récompenses (XP, quête). Tests : après une victoire contre le Slime, l'or du héros augmente de 2 et `monstresVaincus` de 1; après une fuite, rien ne change.

```
Link frappe Slime : 3 dégâts. Il reste 5 PV à Slime.
Slime riposte : 1 dégâts. Il reste 11/20 PV à Link.
```

## Bestiaire (1 point)

Les monstres que le héros peut rencontrer en explorant, dans une liste de dictionnaires privée de `bestiaire.py` (ex. `_BESTIAIRE`). Au moins 5 monstres, de la même forme que ceux du Combat :

```
[
    {'nom': 'Slime', 'pv': 8, 'attaque': 3, 'defense': 0, 'xp': 5, 'or': 2},
    {'nom': 'Gobelin', 'pv': 12, 'attaque': 4, 'defense': 1, 'xp': 8, 'or': 5},
    ...
]
```

Les autres modules obtiennent un monstre seulement avec ces fonctions, toujours sous forme de copie (avec `copierMonstre`). Écrivez et testez toutes ces fonctions, même sans les Quêtes : `monstreParNom` et `monstreFavorise` peuvent alors rester inutilisées dans le jeu.

- `monstreParNom` : retourne une copie du monstre de ce nom, ou `None` s'il est absent (à vérifier avec `if monstre:`). Tests : `'Slime'` donne `{'nom': 'Slime', 'pv': 8, ...}`; `'Licorne'` (absent) donne `None`; après un combat contre le monstre obtenu, le Slime du bestiaire n'a pas perdu de PV.
- `monstreParIndice` : retourne une copie du monstre à cet indice, ou `None` si l'indice est hors de la liste. Tests : `0` donne le 1er monstre; `99` donne `None`.
- `monstreAleatoire` : retourne une copie d'un monstre choisi au hasard.
- `monstreFavorise` : reçoit le nom d'un monstre à favoriser (ex. la cible d'une quête de combat). A 50 % de chance de retourner ce monstre, sinon un monstre au hasard. Tests : sur 100 appels avec `'Slime'`, le Slime sort environ la moitié du temps ou plus; avec un nom absent, donne toujours un monstre au hasard.
- `afficherBestiaire` : affiche chaque monstre avec son détail (PV, attaque, défense, XP, or). Accessible à partir du menu d'actions.

## Quêtes (3 points)

Une quête au hasard est donnée au début de la partie, puis une nouvelle après chaque quête terminée, qui donne une récompense. Deux types de quêtes, selon vos modules :

- **Combat** (requiert le Bestiaire) : vaincre un nombre de monstres d'une espèce. Après chaque combat gagné, la boucle de partie appelle `avancerQuete` et affiche la progression. Elle transmet aussi la cible à `monstreFavorise` (Bestiaire), pour qu'elle apparaisse plus souvent.
- **Récolte** : obtenir des objets dans des zones de récolte (cases de la carte, ou résultat d'« Explorer » sans carte), chacune avec un pourcentage de chance. La progression est affichée avec la carte ou après la fouille.

Les quêtes sont une liste de dictionnaires privée de `quetes.py` (ex. `_QUETES`), d'au moins 5 quêtes, par exemple `{'titre': 'Gelée envahissante', 'type': 'combat', 'cible': 'Slime', 'quantite': 3, 'progression': 0, 'recompense': 15}`.

- `queteAleatoire` : retourne une **copie** d'une quête choisie au hasard.
- `afficherQuete` : affiche le titre et la progression. Test : `Gelée envahissante (Slime) : 1/3`
- `avancerQuete` : reçoit la quête et la dernière action (nom du monstre vaincu ou de l'objet récolté). Si l'action correspond à la cible et que la quantité n'est pas atteinte, augmente la progression. Tests : avec `'Slime'`, passe de `1` à `2`; à `3/3`, reste à `3`; avec `'Gobelin'`, rien ne change.
- `estTerminee` : retourne vrai si la progression atteint la quantité. Tests : `3/3` donne `True`, `2/3` donne `False`.
- `terminerQuete` : reçoit `partie`. Si la quête actuelle est terminée, ajoute la récompense au héros, augmente `quetesTerminees` de 1 et donne une nouvelle quête. Appelée par la boucle de partie et la Carte après chaque action. Tests : à `3/3`, l'or augmente de 15 et une nouvelle quête est donnée; à `2/3`, rien ne change.
- `recolteReussie` : reçoit le pourcentage de chance de la zone et retourne vrai si l'objet est obtenu. Tests : avec `100`, toujours `True`; avec `0`, toujours `False`.
- `explorerZone` : reçoit `partie` et la chance de la zone. Si la quête actuelle est une quête de récolte, fouille la zone avec `recolteReussie` et, si l'objet est obtenu, fait avancer la quête avec `avancerQuete`. Sinon, affiche qu'il n'y a rien d'utile.

**Variante optionnelle : quêtes dans l'ordre.** Les quêtes peuvent être données dans l'ordre de la liste pour raconter une histoire. Chaque quête a alors une clé `histoire`, un court texte affiché quand le joueur la reçoit. `queteAleatoire` est remplacée par :

- `queteSuivante` : reçoit le nombre de quêtes terminées (`partie['stats']['quetesTerminees']`, qui fonctionne aussi après un chargement) et retourne une copie de la quête suivante. Tests : avec `0`, donne la 1re quête; avec `2`, la 3e.

Quand toutes les quêtes de l'histoire sont terminées, vous choisissez : victoire, ou message indiquant qu'il n'y a plus de quête, et la partie continue. Dans ce cas, `terminerQuete` ne donne plus de récompense ni de nouvelle quête.

**Option : boss verrouillé.** Le boss est accessible seulement après un nombre de quêtes terminées de votre choix (ex. 3), vérifié dans la boucle de partie ou la Carte. Si le joueur essaie trop tôt, un message en rouge indique combien de quêtes il lui reste.

## Boutique (2 points)

Requiert l'Inventaire. Le joueur achète de l'équipement et des potions avec son or. Une pièce d'équipement remplace celle de son emplacement. Une potion (emplacement `potions`) ajoute 1 au nombre de potions : elle ne remplace rien, et le code `2` de `acheter` ne s'applique pas.

Les articles sont une liste de tuples privée de `boutique.py` (ex. `_ARTICLES`), au format `(nom, emplacement, valeur, prix)`, par exemple `('Casque de cuir', 'tete', 1, 8)`. Au moins 5 articles.

- `afficherBoutique` : reçoit le héros et affiche les articles numérotés, leur prix et l'or du héros.
- `acheter` : reçoit le héros, l'inventaire et un article. Retourne `0` si l'achat est fait, `1` si l'or manque, `2` si l'équipement actuel est aussi bon. Tests : or insuffisant donne `1` et rien ne change; un casque de 3 avec un casque de 1 donne `0`; le contraire donne `2`.
- `visiterBoutique` : reçoit `partie`. Menu de la boutique jusqu'à ce que le joueur sorte, avec un message clair pour chaque code de `acheter`.

## Personnages non joueurs (2 points)

Le joueur choisit à quel PNJ parler. Chaque réplique est associée à une plage de valeurs (ex. du niveau 1 au niveau 2), selon une valeur de votre choix : niveau du héros (avec la Progression), quêtes terminées, monstres vaincus, or, etc.

Les répliques sont **lues d'un fichier texte** au format `Nom|minimum|maximum|réplique`, une par ligne, bornes incluses. Les PNJ sont un dictionnaire : nom → liste de tuples `(minimum, maximum, réplique)`.

```
Aubergiste|1|2|Bienvenue, voyageur! Une soupe chaude?
Aubergiste|1|99|On raconte qu'un dragon dort à l'est.
Aubergiste|3|99|Ah! Le héros dont tout le monde parle!
Ermite|1|99|La fleur de lune préfère les jardins.
```

- `chargerPnj` : lit le fichier et retourne les PNJ, les répliques d'un même nom dans la même liste. Les lignes mal formées sont ignorées : nombre de champs incorrect, bornes non entières, ou minimum plus grand que le maximum. Fichier absent : message clair, dictionnaire vide. Tests : avec l'exemple, donne `{'Aubergiste': [3 tuples], 'Ermite': [1 tuple]}`; la ligne `Ermite|deux|5|Bonjour` est ignorée.
- `afficherPnj` : affiche les noms des PNJ, numérotés.
- `choisirPnj` : reçoit les PNJ, les affiche et fait choisir le joueur avec `demanderChoix`. Retourne le nom choisi.
- `filtrerRepliques` : reçoit les répliques d'un PNJ et une valeur, et retourne celles dont la plage contient la valeur. Tests : pour l'Aubergiste, `1` donne les 2 premières répliques; `3` donne les 2 dernières; `0` donne `[]`.
- `repliqueAleatoire` : retourne une réplique choisie au hasard dans une liste.
- `afficherDialogue` : affiche le nom et la réplique dans un encadré.
- `parler` : reçoit `partie` et les PNJ. Le joueur choisit un PNJ, qui dit une réplique au hasard parmi celles qui correspondent à la valeur choisie. Aucun PNJ : message clair. Aucune réplique pour cette valeur : le PNJ dit qu'il n'a rien à raconter.

## Inventaire (1 point)

Un dictionnaire avec un emplacement par clé, par exemple `{'tete': 2, 'torse': 0, 'arme': 3, 'potions': 2}`. Chaque emplacement d'équipement contient son bonus (0 = rien d'équipé), et `potions` contient le nombre de potions.

- `creerInventaire` : retourne l'inventaire de départ.
- `afficherInventaire` : affiche chaque emplacement et son bonus.
- `utiliserPotion` : redonne 10 PV sans dépasser `pvMax` et retourne vrai, ou retourne faux s'il n'y a plus de potion. Test : héros à `15/20` avec une potion, donne `20/20`.
- `bonusAttaque` et `bonusDefense` : retournent le bonus total de l'équipement, utilisé par le Combat. L'`arme` s'ajoute à l'attaque, et les autres emplacements d'équipement (sauf `potions`) à la défense. Test : avec `{'tete': 2, 'torse': 1, 'arme': 3, 'potions': 0}`, donnent `3` et `3`.
- `ouvrirInventaire` : reçoit `partie`, affiche l'inventaire et propose de boire une potion.

## Progression (1 point)

Requiert le Bestiaire. Le héros gagne de l'expérience en battant des monstres et monte de niveau. Clés ajoutées au héros : `xp`, `niveau`.

- `xpRequis` : retourne l'XP nécessaire pour passer au niveau suivant (ex. `niveau * 20`). Test : avec `3`, donne `60`.
- `gagnerXp` : reçoit le héros et l'XP du monstre vaincu. Ajoute l'XP, monte de niveau autant de fois que nécessaire et retourne le nombre de niveaux gagnés. Tests : `0` XP donne `0`; assez d'XP pour 2 niveaux donne `2`.
- `monterNiveau` : augmente les statistiques du héros et remet ses PV au maximum.

## Classes de personnage (1 point)

À la création, le joueur choisit une classe, dans un `match`, qui modifie ses statistiques de départ. Clé ajoutée au héros : `classe`.

- `afficherClasses` : affiche au moins 3 classes numérotées avec leurs statistiques.
- `appliquerClasse` : reçoit le héros et le numéro choisi, applique les statistiques de la classe et remet les PV au maximum. Test : avec le mage, le héros a `pvMax` à 16.

## Événements aléatoires (1 point)

Un événement peut survenir pendant l'exploration (une source de soin, une racine, une bourse oubliée). Au moins 4 événements, choisis dans un `match`.

- `tirerEvenement` : retourne le numéro d'un événement, ou `0` si rien n'arrive (ex. 10 % de chance). Test : sur 100 appels, on obtient à la fois des `0` et des événements.
- `appliquerEvenement` : reçoit le héros et le numéro, et applique l'effet sans dépasser `pvMax` ni descendre sous 0. Test : héros à `18/20` et `+5 PV`, donne `20/20`.

## Module personnalisé

Vous avez une idée (artisanat, compagnon, pêche, cycle jour-nuit)? Proposez-la par écrit le plus tôt possible, avec la liste de ses fonctions. L'enseignant fixe sa valeur en points.
