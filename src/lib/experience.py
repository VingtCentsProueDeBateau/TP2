# niveaux, xp, etc.


def xpReq(niveauPresent: int) -> int:
    xpMax: int
    xpMax = (100 * niveauPresent) if niveauPresent != 0 else 20
    return xpMax


def niveauUp(xp: int, xpMax: int, heros: dict[str, int]) -> int:
    """
    Vérifie si le niveau du héros doit augmenter ou non, à utiliser avec ajouterXp() et xpReq()
    
    Args:
        xp (int)
        xpMax (int)
    Returns:
        niv (int)
        xp restante (int)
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


def ajouterXp(enemi: dict[str, int], heros: dict[str, int]) -> int:
    """
    Ajoute l'XP de l'enemi tué à l'XP du héros, à utiliser avec niveauUp()
    
    Args:
        enemi (dict)
    Returns:
        heros (dict)
    """
    heros["xp"] = heros["xp"] + enemi["xp"]
    return heros["xp"]