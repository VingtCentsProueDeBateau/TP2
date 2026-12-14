import random as rd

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
    for i in BESTIAIRE:
        if i.get("nom") == nom:
            return i
    return None


def monstreParIndice(indice: int) -> dict[str, str | int | bool] | None:
    indice2: int = 0
    for i in BESTIAIRE:
        if indice == indice2:
            return i
        else:
            indice2 += 1
    return None


def monstreAleatoire() -> dict[str, str | int | bool]:
    monstre: int = rd.randint(0, 6) # 7 monstres, exclut les 2 gros boss
    return BESTIAIRE[monstre]


print(monstreAleatoire())