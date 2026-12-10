# niveaux, xp, etc.


def xpReq(niveauPresent: int) -> int:
    xpMax: int
    xpMax = (100 * niveauPresent) if niveauPresent != 0 else 20
    return xpMax


def niveauUp(xp: int, xpMax: int) -> bool:
    niveauUp: bool = False
    if xp >= xpMax:
        niveauUp = True
    return niveauUp