import optionsTexte as txt
from typesCustom import Heros

HEROS_BASE: Heros = {"nom": "", "pv": 20, "pvMax": 20, "atk": 5, "defs": 0, "argent": 0, "xp": 0, "niv": 0}


def validerNom(nom: str) -> bool: # fonction validée avec validation
    """Valide le nom du héros avec validation, à utiliser avec demanderNom()
    
    Args:
        nom: le nom entré du héros
    
    Returns:
        valide: booléen qui valide avec validité la validité valide du nom du héros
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
        print(f"{txt.ROUGE}{msgErreur}{txt.RESET}")
    
    return valide


def demanderNom() -> str:
    """Demande le nom du héros au joueur, à utiliser avec validerNom()
    
    Args:
        None
    
    Returns:
        nom: nom entré du héros
    """
    
    nom: str = ""
    if __name__ == "__main__":
        nom = input("Entrez un nom: ").strip()
    
    while not validerNom(nom):
        if __name__ == "__main__":
            nom = input("Entrez un nom: ").strip()
             
    return nom


def creerHeros(nom: str) -> Heros:
    """Crée le dictionnaire du héros avec les statistiques de base et le nom entré
    
    Args:
        nom: le nom du héros
    
    Returns:
        heros: le dictionnaire représentant le héros
    """
    
    heros: Heros
    heros = HEROS_BASE
    heros["nom"] = nom
    
    return heros


def afficherHeros(heros: Heros) -> None:
    """Affiche les statistiques du héros
    
    Args:
        heros: le héros
    
    Returns:
        print les statistiques du héros
    """
    
    print(f"--- Statistiques du Héros ---\nNom: {heros["nom"]}\nSanté: {heros["pv"]}/{heros["pvMax"]}\nAttaque: {heros["atk"]}\nDéfense: {heros["defs"]}\nArgent: {heros["argent"]}\nExpérience:")