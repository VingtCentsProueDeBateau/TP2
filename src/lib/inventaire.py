import equipement as eq
from menu import affichErr, affichSucces, demanderChoix
from typesCustom import Heros, Inventaire, Partie, Equip

def creerInv() -> Inventaire:
    inventaire: Inventaire
    inventaire = {
        "tete": 0,
        "torse": 0,
        "jambes": 0,
        "arme": 0,
        "potionSante": 1
    }
    return inventaire


def affichInv(inv: Inventaire) -> None:
    print(f"---Inventaire---\nTête (défense): +{inv["tete"]}\nTorse (défense): +{inv["torse"]}\nJambes (défense): +{inv["jambes"]}\nArme (attaque): +{inv["arme"]}\nPotions de soin: {inv["potionSante"]}")


def ajouterEquip(equip: Equip, inv: Inventaire) -> Inventaire:
    match equip["slot"]:
        case "tete":
            inv["tete"] = equip["defs"]
        case "torse":
            inv["torse"] = equip["defs"]
        case "jambes":
            inv["jambes"] = equip["defs"]
        case "arme":
            inv["arme"] = equip["atk"]
        case _:
            inv["potionSante"] //= 1
    return inv


def potion(inv: Inventaire, heros: Heros) -> Heros:
    if inv["potionSante"] > 0:
        heros["pv"] += 10
        if heros["pv"] > heros["pvMax"]:
            heros["pv"] = heros["pvMax"]
        inv["potionSante"] -= 1
    else:
        print("Vous n'avez plus de potions! allez en acheter au magasin.")
    return inv and heros


def ouvrirInventaire(partie: Partie, inv: Inventaire, heros: Heros) -> None:
    affichInv(inv)
    choix = demanderChoix("Voulez-vous boire une potion?\nO / N: ", ["o", "n"])
    if choix == "o":
        potion(inv, heros)
    else:
        return None