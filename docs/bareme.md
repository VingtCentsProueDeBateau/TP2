# TP2 – Grille de correction

| Catégorie | Pondération |
|---|---|
| Fonctionnement des modules | 70 % |
| Qualité du code | 30 % |
| Pénalités (français, retard) | soustraites de la note finale |

Toute instruction non vue en classe est retirée du code avant la correction. Le fonctionnement est ensuite évalué sur le code restant.

En équipe, chaque membre est noté sur les modules dont il est responsable dans le `README.md`. La structure du projet et le dépôt Git sont communs à l'équipe. Les commits servent à évaluer la contribution de chaque membre : la note individuelle peut être ajustée selon ce qu'ils montrent.

Le fichier fourni `sauvegarde.py` n'est pas corrigé.

## Fonctionnement des modules (70 %)

Chaque module est corrigé en jouant au jeu, en lisant ses fonctions et en exécutant les tests. Seuls les modules obligatoires et les modules annoncés dans le `README.md` sont corrigés. Un module annoncé mais incomplet est corrigé comme tel.

### Calcul

1. Chaque module reçoit une note de 0 à 100 % : le nombre de critères réussis divisé par le nombre de critères du module. Un critère réussi avec un bogue mineur ou une erreur de signature vaut la moitié.
2. La note de fonctionnement est la moyenne des modules, pondérée par leurs points :

```
Fonctionnement = 70 × somme(points du module × note du module) / somme(points des modules)
```

Si les modules annoncés n'atteignent pas le minimum de la formule, les points manquants comptent comme un module à 0 % :

- en équipe, un module attribué à un membre mais non fait compte à 0 % dans la note de ce membre seulement;
- si l'équipe a annoncé moins de points que le minimum, les points manquants sont partagés également entre les membres. Par exemple, une équipe de 3 qui annonce 17 points au lieu de 20 ajoute 1 point à 0 % dans la note de chaque membre.

Exemple en individuel (8 points) : Menu et boucle de partie (2) à 100 %, Héros (1) à 100 %, Combat (2) à 75 %, Bestiaire (1) à 100 %, Progression (1) à 50 %, Classes de personnage (1) à 100 %. La somme pondérée est 2 + 1 + 1,5 + 1 + 0,5 + 1 = 7 sur 8, soit 87,5 % de 70, donc **61,25 / 70**.

### Critères par module

Les fonctions des modules au choix et du Combat sont des suggestions : un critère est réussi si le comportement demandé est présent, même avec des fonctions renommées, fusionnées ou découpées.

**Menu et boucle de partie (2 points, obligatoire)**

- a) Le menu principal permet une nouvelle partie, le chargement d'une partie et la fin du programme (et le tableau d'honneur, avec ce module).
- b) `demanderChoix` et `indiceDans` fonctionnent : majuscules acceptées, choix invalide redemandé, fouille sans `in` ni `index`.
- c) Le menu d'actions affiche seulement les actions des modules choisis, et la sauvegarde et le chargement fonctionnent.
- d) La fin de partie affiche le résultat et un résumé (statistiques du héros et au moins une autre donnée), puis permet de rejouer (`o`, `O`, `n`, `N`) avec une partie remise à zéro.
- e) Les messages positifs sont en bleu et les négatifs en rouge, et aucune saisie ni fichier absent ne provoque d'exception.

**Héros (1 point, obligatoire)**

- a) `validerNom` respecte l'expression régulière et réussit les tests de l'énoncé.
- b) `demanderNom` redemande le nom avec un message d'erreur clair à chaque refus.
- c) `creerHeros` retourne un héros avec au moins `nom`, `pv`, `pvMax`, `attaque`, `defense` et `or`.
- d) `afficherHeros` affiche les informations du héros, une par ligne.

**Combat (2 points, obligatoire)**

- a) Le combat se joue au tour par tour : le joueur attaque ou fuit, et le monstre riposte s'il lui reste des PV.
- b) `calculerDegats` respecte les bornes (entre 1 et l'attaque, moins la défense, minimum 1).
- c) Chaque tour affiche qui frappe, les dégâts et les PV restants, en bleu pour le héros et en rouge pour le monstre.
- d) Le combat se fait sur une copie : le boss d'origine garde tous ses PV.
- e) Une victoire donne l'or et met à jour les statistiques. Avec l'Inventaire, les bonus d'équipement s'appliquent et les potions sont utilisables.

**Bestiaire (1 point)**

- a) Au moins 5 monstres dans une liste de dictionnaires privée.
- b) `monstreParNom` et `monstreParIndice` retournent une copie, ou `None` si le monstre est absent (fonctions exigées même sans les Quêtes).
- c) `monstreAleatoire` et `monstreFavorise` respectent le hasard demandé.
- d) Le bestiaire est consultable à partir du menu d'actions.

**Carte monde (5 points)**

- a) `chargerCarte` lit le fichier dans un tableau numpy 2D, sans exception si le fichier est absent.
- b) La carte est redessinée avec blessed à chaque déplacement, avec le héros en `@`.
- c) Le héros se déplace avec `w`, `a`, `s`, `d` ou les flèches, sans Entrée, et les murs bloquent le déplacement.
- d) Chaque autre module choisi a un symbole sur la carte, et la case déclenche la bonne action.
- e) `explorer` gère `i`, `h`, `g` et `q` (retour au menu), et la victoire ou la défaite sur la carte termine la partie.

**Quêtes (3 points)**

- a) Au moins 5 quêtes dans une liste de dictionnaires privée, données sous forme de copie.
- b) `avancerQuete` fait avancer seulement la bonne cible, sans dépasser la quantité, et `estTerminee` est exacte.
- c) Une quête terminée donne sa récompense une seule fois, puis une nouvelle quête (ou la fin de l'histoire, avec la variante).
- d) Les quêtes de combat ou de récolte fonctionnent selon les modules choisis.
- e) La progression de la quête est affichée.

**Boutique (2 points)**

- a) Au moins 5 articles dans une liste de tuples privée.
- b) La boutique affiche les articles numérotés, leur prix et l'or du héros.
- c) `acheter` retourne le bon code (0, 1 ou 2) et ne change rien si l'achat est refusé.
- d) Le menu de la boutique fonctionne jusqu'à ce que le joueur sorte, avec un message clair pour chaque code.

**Personnages non joueurs (2 points)**

- a) `chargerPnj` lit le fichier, ignore les lignes mal formées et ne plante pas si le fichier est absent.
- b) Le joueur choisit le PNJ à qui parler, avec `demanderChoix`.
- c) `filtrerRepliques` garde seulement les répliques dont la plage contient la valeur choisie.
- d) La réplique est tirée au hasard et affichée dans un encadré, avec un message clair s'il n'y a aucun PNJ ou aucune réplique.

**Tableau d'honneur (2 points)**

- a) `ajouterScore` ajoute une ligne à la fin du fichier, sans effacer les anciennes.
- b) `lireScores` retourne la liste des parties, ou une liste vide si le fichier est absent.
- c) `trierScores` utilise le tri à bulles ou le tri par sélection, sans `sort`, `sorted` ni `max`.
- d) Le classement est affiché à partir du menu principal, avec la 1re place en évidence.

**Inventaire (1 point)**

- a) L'inventaire est créé et affiché, un emplacement par ligne.
- b) `utiliserPotion` redonne des PV sans dépasser `pvMax`, et refuse s'il n'y a plus de potion.
- c) `bonusAttaque` et `bonusDefense` sont exacts et utilisés par le Combat.
- d) L'inventaire est accessible pendant la partie, avec l'option de boire une potion.

**Progression (1 point)**

- a) `xpRequis` est exacte.
- b) `gagnerXp` fait monter de plusieurs niveaux au besoin et retourne le nombre de niveaux gagnés.
- c) `monterNiveau` augmente les statistiques et remet les PV au maximum.

**Classes de personnage (1 point)**

- a) Au moins 3 classes sont affichées, numérotées avec leurs statistiques.
- b) `appliquerClasse` utilise un `match`, applique les statistiques et remet les PV au maximum.

**Événements aléatoires (1 point)**

- a) Au moins 4 événements, choisis dans un `match`.
- b) `tirerEvenement` retourne parfois `0` et parfois un événement.
- c) `appliquerEvenement` applique l'effet sans dépasser `pvMax` ni descendre sous 0.

**Module personnalisé**

Les critères sont fixés avec l'enseignant lors de l'approbation du module.

## Qualité du code (30 %)

La qualité est évaluée sur l'ensemble du code (en équipe, sur les modules de chaque membre).

| Critère | Pondération | Niveaux |
|---|---|---|
| **Normes de programmation**, incluant le bon choix d'instructions (for ou while, if ou match, etc.) | 15 % | 0 erreur : 15 % · 1 ou 2 erreurs : 12 % · 3 ou 4 erreurs : 9 % · 5 ou 6 erreurs : 6 % · 7 ou 8 erreurs : 3 % · 9 erreurs ou plus : 0 % |
| **Docstrings** (format Google, en français, pour toutes les fonctions) | 5 % | Toutes complètes : 5 % · Manquantes ou incomplètes : 3 % · Aucune : 0 % |
| **Tests des fonctions** (toutes, sauf celles de `main.py`, de la Carte monde et de `sauvegarde.py`) | 5 % | Toutes les fonctions testées : 5 % · Tests incomplets : 3 % · Aucun test : 0 % |
| **Structure du projet et Git**<br/>a) seul `main.py` à la racine de `src/` (fichiers de lancement personnels retirés), modules dans `src/lib/`, tests dans `tests/`<br/>b) `README.md` rempli | 5 % | 2/2 : 5 % · 1/2 : 3 % · 0/2 : 0 % |

Une même erreur répétée à plusieurs endroits compte une seule fois.

**Projet incomplet.** La note de qualité peut être limitée à la proportion des points réalisés, c'est-à-dire des modules dont le code a été écrit, même s'il ne fonctionne pas. Par exemple, avec 4 points réalisés sur 8, la qualité du code ne peut pas dépasser 50 %, soit 15 % sur 30 %. Cette règle n'est pas appliquée systématiquement : l'enseignant peut l'appliquer quand une partie importante du projet n'a pas été faite.

## Pénalités

Les pénalités sont soustraites de la note finale.

| Critère | Pénalité |
|---|---|
| **Français** | 1 % par pourcentage de fautes (voir ci-dessous), maximum 10 % |
| **Retard** | 10 % par jour de retard |

Le taux de fautes est le nombre de fautes divisé par le nombre de mots dans les textes affichés, les docstrings, les commentaires et le `README.md`. La pénalité, en pourcentage de la note, est égale à ce taux arrondi à l'entier inférieur.

Exemple : 5 fautes dans 200 mots donnent un taux de 5 / 200 = 2,5 %, arrondi à 2 %, donc une pénalité de 2 %. Une note de 80 % devient 78 %.
