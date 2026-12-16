import random as rd
import lib.optionsTexte as txt
from lib.typesCustom import Enemi
from lib.combat import copierEnemi

_BESTIAIRE: list[Enemi] = [
    {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5},
    {"nom": "Zombie", "pv": 20, "pvMax": 20, "atk": 3, "defs": 0, "argent": 10, "xp": 10},
    {"nom": "Branche", "pv": 5, "pvMax": 5, "atk": 0, "defs": 0, "argent": 0, "xp": 0},
    {"nom": "Golem", "pv": 30, "pvMax": 30, "atk": 2, "defs": 5, "argent": 20, "xp": 15},
    {"nom": "Gros Zombie", "pv": 40, "pvMax": 40, "atk": 7, "defs": 2, "argent": 40, "xp": 25},
    {"nom": "Squelette", "pv": 10, "pvMax": 10, "atk": 10, "defs": 0, "argent": 10, "xp": 15},
    {"nom": "Gros Slime", "pv": 40, "pvMax": 40, "atk": 4, "defs": 0, "argent": 20, "xp": 20}
]

def enemiParNom(nom: str) -> Enemi | None:
    """Donne le dictionnaire de l'enemi selon le nom de l'enemi dans la liste BESTIAIRE
    
    Args:
        nom: nom de l'enemi
    
    Returns:
        i: dictionnaire de l'enemi
    """
    
    for i in _BESTIAIRE:
        return copierEnemi(i) if i.get("nom") == nom else None


def enemiParIndice(indice: int) -> Enemi | None:
    """Donne le dictionnaire de l'enemi selon son indice dans la liste BESTIAIRE
    
    Args:
        indice: indice de l'enemi dans la liste BESTIAIRE
    
    Returns:
        resultat: dictionnaire de l'enemi
    """
    
    resultat: Enemi | None = None
    if 0 <= indice < len(_BESTIAIRE):
        resultat = copierEnemi(_BESTIAIRE[indice])
    return resultat


def enemiAleatoire() -> Enemi:
    """Donne le dictionnaire d'un enemi aléatoire dans la liste BESTIAIRE
    
    Args:
        None
    
    Returns:
        enemi: dictionnaire de l'enemi dans la liste BESTIAIRE
    """
    
    enemi: int = rd.randint(0, 6) # 7 enemis, exclut les 2 gros boss
    return copierEnemi(_BESTIAIRE[enemi])


def enemiFavorise(nom: str) -> Enemi:
    """Donne l'enemi favorisé la moitié du temps, donne un autre enemi aléatoire de la liste BESTIAIRE le reste du temps
    
    Args:
        enemi: le enemi favorisé
    
    Returns:
        enemiSelect: le enemi sélectionné par l'algorithme
    """
    
    enemi: Enemi | None = None
    if rd.randint(1, 2) == 1:
        enemi = enemiParNom(nom)
    if enemi is None:
        enemi = enemiAleatoire()
    return enemi


def affichBestiaire() -> None:
    """Affiche le bestiaire
    
    Args:
        None
    
    Returns:
        print le bestiaire
    """
    
    nom: str | int = ""
    pv: str | int = 0
    atk: str | int = 0
    defs: str | int = 0
    argent: str | int = 0
    xp: str | int = 0
    for i in _BESTIAIRE:
        nom = i["nom"]
        pv = i["pv"]
        atk = i["atk"]
        defs = i["defs"]
        argent = i["argent"]
        xp = i["xp"]
        print(f"{txt.GRAS}{txt.SOUSL}{nom}{txt.RESET}: {pv} Santé | {atk} Attaque | {defs} Défense | {argent} Argent | {xp} Expérience")