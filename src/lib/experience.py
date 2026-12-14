from typesCustom import Heros, Enemi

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


def niveauUp(xp: int, xpMax: int, heros: Heros) -> int:
    """Monte le niveau du héros et donne l'XP restante
    
    Args:
        xp: l'expérience du héros
        xpMax: l'expérience requise pour passer au prochain niveau
        heros: les statistiques du héros incluant le niveau
    
    Returns:
        xpRest: l'XP restante après le niveau monté
        niv: le nouveau niveau du héros
    """
    
    xpRest: int = 0
    niv: int = heros["niv"]
    niveauUp: bool = False
    
    if xp >= xpMax:
        niveauUp = True
    
    if niveauUp == True:
        xpRest = -(xpMax - xp)
        niv += 1
        
    return xpRest ; niv


def ajouterXp(enemi: Enemi, heros: Heros) -> int:
    """Ajoute l'XP de l'enemi vaincu à l'XP du héros, à utiliser avec niveauUp()
    
    Args:
        enemi: l'enemi tué
        heros: les stats du héros
    
    Returns:
        l'XP du héros
    """
    
    heros["xp"] = heros["xp"] + enemi["xp"]
    return heros["xp"]