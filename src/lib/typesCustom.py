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
    "atk": int,
    "defs": int,
    "argent": int,
    "xp": int,
    "niv": int
})

Partie = TypedDict("Partie", {
    "heros": Heros,
    "stats": dict[str, int | bool],
    "inventaire": dict[str, int]
})

Enemi = TypedDict("Enemi", {
    "nom": str,
    "pv": int, 
    "pvMax": int,
    "atk": int,
    "defs": int,
    "argent": int,
    "xp": int,
    "boss": bool
})

Equip = TypedDict("Equip", {
    "nom": str,
    "slot": str,
    "defs": int,
    "atk": int
})

Inventaire = TypedDict("Inventaire", {
    "tete": int,
    "torse": int,
    "jambes": int,
    "arme": int,
    "pain": int,
    "potionSante": int,
    "potionPoison": int
})