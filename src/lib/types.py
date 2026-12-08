"""
Types partagés par tous les modules du jeu.

À COMPLÉTER : ajoutez dans Heros les clés de vos modules (ex. "xp", "niveau",
"classe", "ligne", "colonne") et dans Partie les sections de vos modules
(ex. "inventaire", "quete").
"""
from typing import TypedDict

Heros = TypedDict("Heros", {
    "nom": str,
    "pv": int,
    "pvMax": int,
    "attaque": int,
    "defense": int,
    "or": int,
    "xp": int,
    "niveau": int
})

Partie = TypedDict("Partie", {
    "heros": Heros,
    "stats": dict[str, int | bool],
    "inventaire": dict[str, int]
})

# Vous pouvez ajouter vos propres TypedDict et alias de types ci-dessous.
