import random as rd
import optionsTexte as txt

BESTIAIRE: list[dict[str, str | int | bool]] = [
    {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5, "boss": False},
    {"nom": "Zombie", "pv": 20, "pvMax": 20, "atk": 3, "defs": 0, "argent": 10, "xp": 10, "boss": False},
    {"nom": "Branche", "pv": 5, "pvMax": 5, "atk": 0, "defs": 0, "argent": 0, "xp": 0, "boss": False},
    {"nom": "Golem", "pv": 30, "pvMax": 30, "atk": 2, "defs": 5, "argent": 20, "xp": 15, "boss": False},
    {"nom": "Gros Zombie", "pv": 40, "pvMax": 40, "atk": 7, "defs": 2, "argent": 40, "xp": 25, "boss": False},
    {"nom": "Squelette", "pv": 10, "pvMax": 10, "atk": 10, "defs": 0, "argent": 10, "xp": 15, "boss": False},
    {"nom": "Gros Slime", "pv": 40, "pvMax": 40, "atk": 4, "defs": 0, "argent": 20, "xp": 20, "boss": False},
    {"nom": "Dragon", "pv": 100, "pvMax": 100, "atk": 15, "defs": 10, "argent": 100, "xp": 100, "boss": True},
    {"nom": "Titan", "pv": 200, "pvMax": 200, "atk": 40, "defs": 20, "argent": 500, "xp": 500, "boss": True}
]

def monstreParNom(nom: str) -> dict[str, str | int | bool] | None:
    """Donne le dictionnaire du monstre selon le nom du monstre dans la liste BESTIAIRE
    
    Args:
        nom: nom du monstre
    
    Returns:
        i: dictionnaire du monstre
    """
    
    for i in BESTIAIRE:
        return i if i.get("nom") == nom else None


def monstreParIndice(indice: int) -> dict[str, str | int | bool] | None:
    """Donne le dictionnaire du monstre selon son indice dans la liste BESTIAIRE
    
    Args:
        indice: indice du monstre dans la liste BESTIAIRE
    
    Returns:
        i: dictionnaire du monstre
    """
    
    indice2: int = 0
    for i in BESTIAIRE:
        if indice2 == indice:
            return i
        else:
            indice2 += 1


def monstreAleatoire() -> dict[str, str | int | bool]:
    """Donne le dictionnaire d'un monstre aléatoire dans la liste BESTIAIRE
    
    Args:
        None
    
    Returns:
        monstre: dictionnaire du monstre dans la liste BESTIAIRE
    """
    
    monstre: int = rd.randint(0, 6) # 7 monstres, exclut les 2 gros boss
    return BESTIAIRE[monstre]


def monstreFavorise(monstre: str) -> dict[str, str | int | bool] | None:
    """Donne le monstre favorisé la moitié du temps, donne un autre monstre aléatoire de la liste BESTIAIRE le reste du temps
    
    Args:
        monstre: le monstre favorisé
    
    Returns:
        monstreSelect: le monstre sélectionné par l'algorithme
    """
    
    pileOuFace: int = rd.randint(0, 1)
    monstreSelect: dict[str, str | int | bool] | None
    if pileOuFace:
        monstreSelect = monstreParNom(monstre)
    else:
        monstreSelect = monstreAleatoire()
    return monstreSelect


def afficherBestiaire() -> None:
    """Affiche le bestiaire
    
    Args:
        None
    
    Returns:
        print le bestiaire
    """
    
    nom: str | int | bool = ""
    pv: str | int | bool = 0
    atk: str | int | bool = 0
    defs: str | int | bool = 0
    argent: str | int | bool = 0
    xp: str | int | bool = 0
    for j in BESTIAIRE:
        nom = j["nom"]
        pv = j["pv"]
        atk = j["atk"]
        defs = j["defs"]
        argent = j["argent"]
        xp = j["xp"]
        print(f"{txt.GRAS}{txt.SOUSL}{nom}{txt.RESET}: {pv} Santé | {atk} Attaque | {defs} Défense | {argent} Argent | {xp} Expérience")