import random as rd
from typesCustom import Enemi, Heros, Inventaire, Partie
from menu import affichErr, affichSucces, demanderChoix
from bestiaire import enemiAleatoire
from inventaire import *

_BOSS: Enemi = {
    "nom": "Dragon", 
    "pv": 100, 
    "pvMax": 100, 
    "atk": 15, 
    "defs": 10, 
    "argent": 100, 
    "xp": 100
}

def copierEnemi(enemi: Enemi) -> Enemi:
    """Donne une copie de l'enemi fourni en argument
    
    Args:
        enemi: l'enemi à copier
    
    Returns:
        copieEnemi: l'enemi copié
    """
    
    copieEnemi: Enemi
    copieEnemi = {
        "nom": enemi["nom"],
        "pv": enemi["pv"],
        "pvMax": enemi["pvMax"],
        "atk": enemi["atk"],
        "defs": enemi["defs"],
        "argent": enemi["argent"],
        "xp": enemi["xp"]
    }
    return copieEnemi


def enemiBoss() -> Enemi:
    """Donne une copie du boss
    
    Args:
        None
    
    Returns:
        boss: copie de _BOSS
    """
    
    boss: Enemi
    boss = copierEnemi(_BOSS)
    return boss


def calcDegat(atk: int, defs: int) -> int:
    """Calcule les dégâts infligés avec +/- 30% de dégats avant la défense
    
    Args:
        atk: attaque du héros
        defs: défense de l'enemi
    
    Returns:
        degat: dégâts infligés à l'enemi
    """
    
    degatMin: int
    degatMax: int
    degat: int
    
    degatMin = round(atk * 0.7)
    degatMax = round(atk * 1.3) # un peu plus de sens que purement aléatoire
    
    degat = rd.randint(degatMin, degatMax) - defs
    if degat < 1:
        degat = 1
    return degat


def affichBataille(heros: Heros, enemi: Enemi) -> None:
    """Affiche les statistiques du héros et de l'enemi en bataille
    
    Args:
        heros: statistiques du héros
        enemi: statistiques de l'enemi
    
    Returns:
        None
    """
    
    print(f"{heros['nom']} {heros['pv']}/{heros['pvMax']} PV vs {enemi['nom']} {enemi['pv']} PV")
    
    
def bataille(heros: Heros, inv: Inventaire) -> bool:
    enemi: Enemi = enemiAleatoire()
    bataille: bool = True
    gagne: bool = False
    degatPrint: int = 0
    atk: str = "a"
    
    while bataille:
        print(f"{heros['nom']} rencontre {enemi['nom']}!")
        atk = input("ENTRÉE pour attaquer\nF pour fuir\nVotre choix: ").strip()
        
        if atk == "":
            degatPrint = calcDegat((heros["atk"] + inv["arme"]), enemi["defs"])
            enemi["pv"] -= degatPrint
            print(f"{heros['nom']} attaque {enemi['nom']} pour {degatPrint} dégâts!\nIl reste {enemi['pv']}PV à {enemi['nom']}.")
            
            if enemi["pv"] <= 0:
                print(f"{heros['nom']} a vaincu {enemi['nom']}!")
                gagne = True
                bataille = False
        else:
            bataille = False
            print(f"{heros['nom']} a fuit {enemi['nom']}!")
            
        degatPrint = calcDegat((enemi["atk"]), heros["defs"])
        heros["pv"] -= degatPrint
        print(f"{enemi['nom']} attaque {heros['nom']} pour {degatPrint} dégâts!\nIl reste {heros['pv']}PV à {heros['nom']}.")
        
        if heros["pv"] <= 0:
            print(f"{heros['nom']} est mort!")
            bataille = False

    return gagne


def lancerCombat(partie: Partie, heros: Heros, inv: Inventaire) -> bool:
    