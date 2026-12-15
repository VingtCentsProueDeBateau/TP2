import random as rd
import optionsTexte as txt
from typesCustom import Enemi
from combat import copierEnemi

_BESTIAIRE: list[Enemi] = [
    {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5},
    {"nom": "Zombie", "pv": 20, "pvMax": 20, "atk": 3, "defs": 0, "argent": 10, "xp": 10},
    {"nom": "Branche", "pv": 5, "pvMax": 5, "atk": 0, "defs": 0, "argent": 0, "xp": 0},
    {"nom": "Golem", "pv": 30, "pvMax": 30, "atk": 2, "defs": 5, "argent": 20, "xp": 15},
    {"nom": "Gros Zombie", "pv": 40, "pvMax": 40, "atk": 7, "defs": 2, "argent": 40, "xp": 25},
    {"nom": "Squelette", "pv": 10, "pvMax": 10, "atk": 10, "defs": 0, "argent": 10, "xp": 15},
    {"nom": "Gros Slime", "pv": 40, "pvMax": 40, "atk": 4, "defs": 0, "argent": 20, "xp": 20}
    #{"nom": "Dragon", "pv": 100, "pvMax": 100, "atk": 15, "defs": 10, "argent": 100, "xp": 100},
    #{"nom": "Titan", "pv": 200, "pvMax": 200, "atk": 40, "defs": 20, "argent": 500, "xp": 500}
]

def enemiParNom(nom: str) -> Enemi | None:
    """Donne le dictionnaire du enemi selon le nom du enemi dans la liste BESTIAIRE
    
    Args:
        nom: nom du enemi
    
    Returns:
        i: dictionnaire du enemi
    """
    
    for i in _BESTIAIRE:
        return copierEnemi(i) if i.get("nom") == nom else None


def enemiParIndice(indice: int) -> Enemi | None:
    """Donne le dictionnaire du enemi selon son indice dans la liste BESTIAIRE
    
    Args:
        indice: indice du enemi dans la liste BESTIAIRE
    
    Returns:
        i: dictionnaire du enemi
    """
    
    indice2: int = 0
    for i in _BESTIAIRE:
        if indice2 == indice:
            return copierEnemi(i)
        else:
            indice2 += 1


def enemiAleatoire() -> Enemi:
    """Donne le dictionnaire d'un enemi aléatoire dans la liste BESTIAIRE
    
    Args:
        None
    
    Returns:
        enemi: dictionnaire du enemi dans la liste BESTIAIRE
    """
    
    enemi: int = rd.randint(0, 6) # 7 enemis, exclut les 2 gros boss
    return copierEnemi(_BESTIAIRE[enemi])


def enemiFavorise(enemi: str) -> Enemi | None:
    """Donne le enemi favorisé la moitié du temps, donne un autre enemi aléatoire de la liste BESTIAIRE le reste du temps
    
    Args:
        enemi: le enemi favorisé
    
    Returns:
        enemiSelect: le enemi sélectionné par l'algorithme
    """
    
    pileOuFace: int = rd.randint(0, 1)
    enemiSelect: Enemi
    if pileOuFace:
        enemiSelect = enemiParNom(enemi) # À RÉGLER
    else:
        enemiSelect = enemiAleatoire()
    return copierEnemi(enemiSelect)


def afficherBestiaire() -> None:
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
    for j in _BESTIAIRE:
        nom = j["nom"]
        pv = j["pv"]
        atk = j["atk"]
        defs = j["defs"]
        argent = j["argent"]
        xp = j["xp"]
        print(f"{txt.GRAS}{txt.SOUSL}{nom}{txt.RESET}: {pv} Santé | {atk} Attaque | {defs} Défense | {argent} Argent | {xp} Expérience")