import couleurs as co
from typesCustom import Heros

HEROS_BASE: Heros = {"nom": "", "pv": 20, "pvMax": 20, "atk": 5, "defs": 0, "argent": 0, "xp": 0, "niv": 0}


def validerNom(nom: str) -> bool: # fonction validée avec validation
    """
    Retourne la validité du nom entré
    
    Args: nom (str)
    Returns: valide (bool)
    """
    
    valide: bool = False
    msgErreur: str = ""
    
    if nom.isnumeric():
        valide = False
        msgErreur = "Le nom entré contient des caractères invalides."
    elif not nom.isascii():
        valide = False
        msgErreur = "Le nom entré contient des caractères invalides."
    elif nom == "":
        valide = False
        msgErreur = "Le nom entré ne doit pas être vide."
    elif not nom[0].isalpha():
        valide = False
        msgErreur = "Le nom doit commencer par une lettre."
    elif len(nom) < 3:
        valide = False
        msgErreur = "Le nom entré est trop court."
    elif len(nom) > 15:
        valide = False
        msgErreur = "Le nom entré est trop long."
    elif nom.isascii():
        compteur: int = 0
        for i in range(len(nom)):
            if nom[i].isnumeric():
                compteur += 1
        if compteur > 1:
            valide = False
            msgErreur = "Le nom entré contient trop de chiffres"
        else:
            valide = True
    elif nom == "Vinraymi":
        msgErreur = "VOLEUR."
    else:
        valide = True
        
    if not valide:
        print(f"{co.ROUGE}{msgErreur}{co.RESET}")
    
    return valide


def demanderNom() -> str:
    """
    Demande un nom, valide le nom et le retourne
    
    Args:
    Returns: nom (str)
    """
    
    nom: str = ""
    if __name__ == "__main__":
        nom = input("Entrez un nom: ").strip()
    
    while not validerNom(nom):
        if __name__ == "__main__":
            nom = input("Entrez un nom: ").strip()
             
    return nom


def creerHeros(nom: str) -> Heros:
    """
    Crée le héros avec son nom et ses stats
    
    Args: nom (str)
    Returns: hero (dict)
    """
    
    heros: Heros
    heros = HEROS_BASE
    heros["nom"] = nom
    
    return heros


def afficherHeros(heros: Heros) -> str:
    """
    Affiche les statistiques du héros 
    
    Args:
        heros (dict)
    Returns:
        stats (str)
    """
    stats: str
    
    stats = f"--- Statistiques du Héros ---\nNom: {heros["nom"]}\nSanté: {heros["pv"]}/{heros["pvMax"]}\nAttaque: {heros["atk"]}\nDéfense: {heros["defs"]}\nArgent: {heros["argent"]}\nExpérience:"
    return stats