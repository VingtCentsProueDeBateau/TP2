from lib.menu import demanderChoix, affichErr, affichSucces
from lib.typesCustom import Heros, Inventaire, Partie

def creerInv() -> Inventaire:
    """Crée l'inventaire de départ du héros.
    
    Args:
        None
    
    Returns:
        inv: l'inventaire créé
    """
    
    inv: Inventaire
    inv = {
        "tete": 0,
        "torse": 0,
        "jambes": 0,
        "arme": 0,
        "potionSante": 1
    }
    return inv


def affichInv(inv: Inventaire) -> None:
    """Affiche les éléments de l'inventaire avec les statistiques
    
    Args:
        inv: inventaire
    
    Returns:
        None
    """
    
    print(f"---Inventaire---\nTête (défense): +{inv["tete"]}\nTorse (défense): +{inv["torse"]}\nJambes (défense): +{inv["jambes"]}\nArme (attaque): +{inv["arme"]}\nPotions de soin: {inv["potionSante"]}")


def bonusAtk(inv: Inventaire) -> int:
    """Donne le bonus d'attaque d'une arme
    
    Args:
        inv: inventaire
    
    Returns:
        bonus: le bonus d'attaque
    """
    
    bonus: int = inv["arme"]
    return bonus


def bonusDefs(inv: Inventaire) -> int:
    """Donne le bonus de défense de l'armure
    
    Args:
        inv: inventaire
    
    Returns:
        bonus: le bonus de défense total
    """
    
    bonus: int = inv["tete"] + inv["torse"] + inv["jambes"]
    return bonus


def potion(heros: Heros, inv: Inventaire) -> bool:
    """Utilise une potion, donne 10 santé
    
    Args:
        heros: le héros
        inv: l'inventaire
    
    Returns:
        bu: booléen
    """
    bu: bool = False
    if inv["potionSante"] > 0:
        inv["potionSante"] -= 1
        heros["pv"] += 10
        if heros["pv"] > heros["pvMax"]:
            heros["pv"] = heros["pvMax"]
        bu = True
    return bu


def ouvrirInventaire(partie: Partie) -> None:
    affichInv(partie["inventaire"])
    if partie["inventaire"]["potionSante"] > 0:
        choix: str = demanderChoix("Boire une potion?\n(O / N) ", ["o", "n"])
        if choix == "o":
            if potion(partie["heros"], partie["inventaire"]):
                affichSucces(
                    f"Potion bue! PV soignés: {partie['heros']['pv']}/{partie['heros']['pvMax']}"
                )
            else:
                affichErr("Vous n'avez plus de potion.")
    else:
        print("Vous n'avez aucune potion.")