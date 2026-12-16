import random as rd
from lib.typesCustom import Enemi, Heros, Inventaire, Partie
from lib.menu import affichErr, affichSucces, demanderChoix
from lib.inventaire import *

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
    
    
def bataille(heros: Heros, enemi: Enemi, inv: Inventaire) -> bool:
    fuite: bool = False
    choix: str = ""
    atkTot: int = 0
    degatHeros: int = 0
    defsTot: int = 0
    degatEnemi: int = 0
    gagne: bool = False

    while heros["pv"] > 0 and enemi["pv"] > 0 and not fuite:
        affichBataille(heros, enemi)
        print("1: Attaquer\n2: Boire une potion\n3: Fuir")
        choix = demanderChoix("Action: ", ["1", "2", "3"])
        
        if choix == "1":
            atkTot = heros["atk"] + bonusAtk(inv)
            degatHeros = calcDegat(atkTot, enemi["defs"])
            enemi["pv"] -= degatHeros
            
            if enemi["pv"] < 0:
                enemi["pv"] = 0
            affichSucces(f"{heros['nom']} frappe {enemi['nom']}: {degatHeros} dégâts.\nIl reste {enemi['pv']} PV à {enemi['nom']}.")
            
        elif choix == "2":
            if potion(heros, inv):
                affichSucces(f"{heros['nom']} boit une potion: {heros['pv']}/{heros['pvMax']} PV.")
            else:
                affichErr("Aucune potion disponible!")
                
        else:
            fuite = True
            affichErr(f"{heros['nom']} prend la fuite!")

        if enemi["pv"] > 0 and not fuite:
            defsTot = heros["defs"] + bonusDefs(inv)
            degatEnemi = calcDegat(enemi["atk"], defsTot)
            heros["pv"] -= degatEnemi
            
            if heros["pv"] < 0:
                heros["pv"] = 0
            affichErr(f"{enemi['nom']} riposte: {degatEnemi} dégâts.\nIl reste {heros['pv']}/{heros['pvMax']} PV à {heros['nom']}.")

    gagne = True if enemi["pv"] <= 0 and not fuite else False
    return gagne


def lancerCombat(partie: Partie, enemi: Enemi) -> bool:
    gagne: bool
    gagne = bataille(partie["heros"], enemi, partie["inventaire"])
    if gagne:
        partie["heros"]["argent"] += enemi["argent"]
        partie["stats"]["enemisVaincus"] += 1
        if enemi["nom"] == _BOSS["nom"]:
            partie["stats"]["bossVaincus"] = True
        affichSucces(f"Victoire contre {enemi['nom']} ! Vous gagnez {enemi['argent']} or.")
    return gagne