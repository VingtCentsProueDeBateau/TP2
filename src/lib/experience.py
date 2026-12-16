from lib.typesCustom import Heros
from lib.menu import affichSucces

def xpReq(niveauPresent: int) -> int:
    """Détermine l'XP requise pour passer au prochain niveau
    
    Args:
        niveauPrésent: le niveau du joueur (stocké)
    
    Returns:
        xpMax: l'XP requise pour passer au prochain niveau
    """
    
    xpMax: int
    xpMax = (100 * niveauPresent) if niveauPresent != 0 else 20
    return xpMax


def niveauUp(heros: Heros) -> None:
    """Monte le niveau du héros et donne l'XP restante
    
    Args:
        heros: les statistiques du héros incluant le niveau
    
    Returns:
        None
    """
    
    heros["niv"] += 1
    heros["pvMax"] += 4
    heros["atk"] += 1
    heros["defs"] += 1
    heros["pv"] = heros["pvMax"]
    affichSucces(f"Niveau supérieur! {heros['nom']} passe au niveau {heros['niv']} (PV max: {heros['pvMax']}, Attaque: {heros['atk']}, Défense: {heros['defs']}).")


def gagnerXp(heros: Heros, xp: int) -> int:
    """Ajoute de l'XP au héros et déclenche les montées de niveau nécessaires.

    Args:
        heros: heros
        xp: xp gagnée

    Returns:
        nivGagnes: nombre de niveaux gagnés
    """
    nivGagnes: int = 0
    heros["xp"] += xp
    while heros["xp"] >= xpReq(heros["niv"]):
        heros["xp"] -= xpReq(heros["niv"])
        niveauUp(heros)
        nivGagnes += 1
    return nivGagnes