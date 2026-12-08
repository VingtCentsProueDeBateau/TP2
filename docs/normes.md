# 420-1C7 - Normes Python, commandes vues et commandes refusées

Règle générale (TP0 et TP1): toute instruction non vue en classe est retirée du code avant la correction.

## 1. Normes de programmation

### Fichiers

- Extension `.py`
- Nom des modules et des fichiers de données en notation serpent: minuscules, sans accent, mots séparés par `_`
- Un fichier de tests porte le nom du module suivi de `_test.py`
- Structure: code dans `src`, tests dans `tests`, `pytest.ini` à la racine
- Un module secondaire contient seulement des fonctions, des constantes ou des types, sans autre code global (exception au TP2: une liste privée dans un module)

### Ordre dans un fichier

1. Imports
2. Constantes
3. Fonctions
4. Variables
5. Logique

Dans une fonction: constantes, variables, logique, puis `print` et `return`, s'il y a lieu.

### Langue

- Code en français ou en anglais, mais constant
- Documentation, commentaires et sorties du terminal en français

### Imports

- Seulement ce qui est utilisé dans le fichier

### Identificateurs

- Significatifs, concis et explicites
- Débutent par une lettre ou `_`, contiennent seulement des lettres sans accent, des chiffres et des `_`
- Pas un mot réservé

| Élément | Notation | Exemple |
|---|---|---|
| Constante | serpent criant | `VALEUR_MAXIMALE` |
| Variable, paramètre | chameau | `nombreJoueurs` |
| Fonction | chameau, verbe à l'infinitif | `calculerSomme` |
| Module, fichier | serpent | `mathematique_tableau.py` |
| Type nommé ou créé | débute par une majuscule | `ListeNotes` |
| Fonction privée | préfixe `_` | `_calculerTotal` |

### Typage

- Toutes les variables, constantes, paramètres et types de retour sont typés
- Tableaux numpy typés avec `numpy.typing`: `npt.NDArray[np.int_]`
- Fonction sans `return`: type de retour `None`
- Listes, tableaux et ensembles: un seul type d'éléments
- Dictionnaires: un seul type de clés, plusieurs types de valeurs permis avec `|`
- Un alias de type et un `TypedDict` ne se typent pas

### Fonctions

- Maximum une trentaine de lignes (avertissement seulement)
- Déclarées ensemble, au même niveau, avant les variables et le code global
- Pas de `input` ni de `print`, sauf si c'est l'objectif de la fonction
- Toute donnée nécessaire est reçue en argument (les constantes globales sont permises)
- Un seul `return`, à la dernière ligne
- Paramètres avec valeur par défaut à la fin de la signature
- 2 lignes vides après une fonction

### Commentaires

- Docstring Google pour toutes les fonctions, sans les sections `Args` et `Returns` vides
- Sinon, commenter seulement le code non trivial
- Pas de code en commentaire inutile, pas de code de débogage, pas de code mort

### Aération et indentation

- Paragraphes séparés par une ligne vide, maximum 2 sauts de ligne consécutifs
- Ligne vide entre les constantes, les variables et les fonctions
- 4 espaces par niveau, pas de tabulations
- Pas d'espace à l'intérieur des crochets: `[7, 42]`
- Opérateur unaire collé, opérateur binaire entouré d'espaces: `-a / b * 42`

### Élégance

- Pas de pléonasme: `if estValide:` et non `if estValide == True:`
- `if compte:` au lieu de `if compte != 0:`
- Deux `if` opposés deviennent un `if`/`else`
- Affecter directement un booléen: `majeur = age >= AGE_MAJEUR`
- Sortir du `if`/`else` les instructions répétées
- Pas de bloc vide (`pass`), inverser la condition
- Limiter l'imbrication, combiner les conditions avec `and`
- `try`/`except`/`else` minimaux
- `match` si au moins 4 cas, valeurs précises et même variable (3 cas: au choix)
- `for` si le nombre de répétitions est connu, sinon `while`

## 2. Commandes vues

### Types et opérateurs

- Types: `int`, `float`, `bool`, `str`, `None`, `complex` et `bytes` (mention)
- Arithmétiques: `+ - * / // % **`
- Comparaison: `== != < > <= >=`, enchaînement `1 <= nb <= 3`
- Logiques: `not and or`
- Chaînes: `+` (concaténer), `*` (répéter)
- Affectation: `= += -= *= /= //= %= **=`
- Recherche: `in`, `not in`
- *Truthy* et *falsy*

### Structures de contrôle

- `if`, `elif`, `else`, opérateur ternaire `a if condition else b`
- `match`, `case`, `case _`, `case 1 | 2`, garde `case nb if ...`
- `for ... in`, `range(fin)`, `range(début, fin)`, `range(début, fin, pas)`
- `while`
- `try`, `except`, `except (A, B)`, `else`
- `with`

### Exceptions vues

- À intercepter: `ValueError`, `ZeroDivisionError`, `FileNotFoundError`
- Mentionnées: `KeyError`, `IndexError`, `TypeError`, `RuntimeError`, `NameError`, `UnboundLocalError`, `EOFError`, `StopIteration`

### Fonctions et modules

- `def`, `return`, valeurs par défaut, `-> type`
- `import m`, `import a.b`, `import m as x`, `from m import f`, `from m import f as g`, `from m import *` (modules de constantes ou de types seulement)
- Fonction ou donnée privée avec `_`
- `sys.path` (mention)

### Console

- `print` avec `sep`, `end` et `flush`
- `input`
- f-strings et codes de formatage: `:<8 :>8 :^8 :*>8 :02d :=8 :+ :- : :, :_ :b :c :d :e :E :.2f :.2F :g :G :o :x :X :%`
- `"...".format(...)`, `"..." % (...)`

### Fonctions intégrées

- Conversion: `bool`, `int`, `float`, `str`
- `type`, `abs`, `bin`, `chr`, `format`, `hex`, `max`, `min`, `oct`, `pow`, `round`, `ord`, `len`
- Création de structures: `dict(a=1)`, `set(...)`

### Chaînes

- Casse: `capitalize`, `upper`, `lower`, `casefold`, `swapcase`, `title`
- Alignement: `center`, `ljust`, `rjust`, `expandtabs`
- Nettoyage: `strip`, `lstrip`, `rstrip`, `removeprefix`, `removesuffix`, `replace`
- Recherche: `count`, `startswith`, `endswith`, `find`, `rfind`
- Vérification: `isalnum`, `isalpha`, `isascii`, `isdecimal`, `isdigit`, `isnumeric`, `islower`, `isupper`, `istitle`, `isspace`
- Découper et rassembler: `split()`, `split(sep)`, `join`
- `s[i]`, parcours lettre par lettre ou par indice

### math

- Constantes: `pi`, `e`
- Arrondi: `ceil`, `floor`, `trunc`
- `comb`, `perm`, `factorial`, `gcd`, `lcm`
- `copysign`, `fabs`, `fmod`
- `isclose`, `isfinite`, `isinf`, `isnan`
- `isqrt`, `sqrt`, `cbrt`, `pow`, `exp`, `exp2`
- `log`, `log2`, `log10`
- Mention: trigonométrie, `degrees`, `radians`, fonctions hyperboliques

### random et time

- `random.random`, `randint`, `randrange`, `uniform`, `seed`
- `time.sleep`

### Tableaux numpy

- `np.array(valeurs)`, `np.array(valeurs, type)`, `np.empty`, `np.zeros`, `np.full`
- Types: `np.int_`, `np.str_`, `"U20"`, `np.uint8` (mention)
- `tab[i]`, `len(tab)`, parcours par indice ou *foreach*
- `tab.tolist()`
- `np.random.shuffle(tab)`: seulement dans l'atelier 16, en option

### Listes

- `[]`, `lst[i]`, indices négatifs
- `append`, `insert`, `pop()`, `pop(i)`, `remove`, `clear`
- `+` (mettre bout à bout), `*` (répéter)
- Découpage `[début:fin:pas]`, copie `[:]`
- Compréhension de liste, avec `if` ou ternaire
- `len`, `for`, `in`

### Tuples

- `(1, 2)`, `t[0]`, dépaquetage `x, y = t`
- `len`, `for`, `in`, découpage

### Ensembles

- `{1, 2}`, `set()`, `set([1, 2])`
- Modifier: `add`, `remove`, `discard`, `pop`, `clear`, `update`, `intersection_update`, `difference_update`, `symmetric_difference_update`, `|= &= -= ^=`
- Combiner: `union`, `intersection`, `difference`, `symmetric_difference`, `| & - ^`
- Comparer: `isdisjoint`, `issubset`, `issuperset`, `< <= > >= ==`
- `len`, `for`, `in`

### Dictionnaires

- `{'a': 1}`, `dict(a=1)`, `{}`
- `d[cle]`, `get`, `d[cle] = valeur`, `del d[cle]`, `pop(cle)`, `pop(cle, défaut)`, `popitem`, `clear`
- `len`, `for cle in d`, `in` (sur les clés)

### Types nommés et créés

- Alias: `Point = tuple[int, int]`
- `typing.NewType`
- `typing.TypedDict`, syntaxe fonctionnelle
- Union de types: `str | int`

### Fichiers

- `open(nom, mode, encoding='utf-8')`, modes `'r'`, `'w'`, `'a'`, toujours avec `with`
- `file.read()`, `file.write()`
- `pathlib.Path`: `read_text`, `write_text`, `exists`

### Regex (`re`)

- `findall`, `search`, `fullmatch`, `finditer`, `split`, `sub`
- `group()`, `group(n)`, `span()`
- `flags=re.IGNORECASE`, `re.MULTILINE` (mention)
- Chaîne *raw* `r"..."`

### Tests (pytest)

- `assert`
- `pytest.approx`
- `np.testing.assert_array_equal`
- `capsys.readouterr().out`, `monkeypatch.setattr`, `io.StringIO`
- `random.seed`
- `unittest.mock.Mock(side_effect=...)`: hors matière, mais permis
- `# pyright: reportPrivateUsage=false`

### Algorithmes

- Fouille séquentielle, tri à bulles, tri par sélection

### Annexe console (facultatif)

- Codes ANSI `\033[...`: style, couleurs, position du curseur, effacement
- `blessed.Terminal`: `bold`, `italic`, `underline`, couleurs (`red`, `on_red`, `bold_red_on_blue`, etc.), `color`, `color_rgb`, `clear`, `home`, `move_xy`, `location`, `hide_cursor`, `normal_cursor`, `fullscreen`, `cbreak`, `inkey`, `width`, `height`
- Seulement dans le corrigé A1: `term.reverse`, `time.time`

## 3. Commandes refusées explicitement

### Interdites dans tout le cours

- `break`, `continue`
- `raise`
- `exit()`, `quit()`, `sys.exit()`, `os._exit()`
- Plus d'un `return`, ou `return` ailleurs qu'à la dernière ligne
- `return` dans une boucle ou une condition
- Toute autre façon de contourner une boucle, de sortir d'une fonction ou de terminer le programme
- `global`
- Variable globale utilisée dans une fonction
- Fonction déclarée dans une autre fonction
- Arguments nommés à l'appel d'une fonction écrite par l'étudiant: `saluer(nom="Phil")` (permis pour les autres fonctions, par exemple `print(sep='')`)
- Code global dans un module secondaire, autre que des constantes et des types
- `pass` pour un bloc vide

### Permises seulement dans un contexte

| Commande | Contexte |
|---|---|
| `assert` | Fichiers de tests seulement |
| `# pyright: reportPrivateUsage=false` | Fichiers de tests seulement |
| `is None` | Exceptionnellement, avec le résultat de `re.search` et `re.fullmatch` |
| Fonctions de listes | Celles de la page Listes et `remove` seulement, au TP2 (donc pas `sort`, `reverse`, `index`, `count`, `extend`, `copy`) |
| `from m import *` | Modules de constantes ou de types seulement, refusé pour les modules de fonctions |
| `blessed` | Seule bibliothèque d'interface acceptée au TP1 (`curses`, `rich`, `colorama`, etc. refusées) |

### Déconseillées

- `:=` (« nous allons éviter cet opérateur »)
- Opérateurs binaires sur les nombres: `& | ^ ~ << >>` et leurs affectations (« nous n'utiliserons pas »)
- `else` après un `for` ou un `while` (« ne sera pas utile »)
- Liste de types mélangés
- Tuple sans parenthèses `1, 2`, et `tuple([1, 2])`
- `{}` pour un ensemble vide
- `open` sans `with` ou sans `encoding`