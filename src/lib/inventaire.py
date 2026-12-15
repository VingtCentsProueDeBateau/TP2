from menu import affichErr, affichSucces, demanderChoix
from typesCustom import Heros, Inventaire, Partie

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


def pot(heros: Heros, inv: Inventaire) -> bool:
    