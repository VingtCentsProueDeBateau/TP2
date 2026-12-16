import re
from lib.typesCustom import Heros
from lib.menu import affichErr

def validerNom(nom: str) -> bool: # fonction validée avec validation
    """Valide le nom du héros avec validation, à utiliser avec demanderNom()
    
    Args:
        nom: le nom entré du héros
    
    Returns:
        valide: booléen qui valide avec validité la validité valide du nom du héros
    """
    
    motif: str
    valide: bool
    
    if nom.lower() == "vinraymi": # IMPOSTEUR!
        valide = False
    else: 
        nom = nom.strip()
        motif = r"^[A-Za-z][A-Za-z -]{2,14}$" # Gemini
        valide = re.match(motif, nom) is not None
    return valide


def demanderNom() -> str:
    """Demande le nom du héros au joueur, à utiliser avec validerNom()
    
    Args:
        None
    
    Returns:
        nom: nom entré du héros
    """
    
    nom: str
    nom = input("Entrez le nom du héros: ")
    while not validerNom(nom): 
        affichErr(
            "Nom invalide : 3 à 15 caractères, commence par une lettre, "
            "uniquement des lettres sans accent, espaces ou traits d'union."
        )
        nom = input("Entrez le nom du héros: ")  
    return nom


def creerHeros(nom: str) -> Heros:
    """Crée le dictionnaire du héros avec les statistiques de base et le nom entré
    
    Args:
        nom: le nom du héros
    
    Returns:
        heros: le dictionnaire représentant le héros
    """
    
    heros: Heros = {
        "nom": nom,
        "pv": 20,
        "pvMax": 20,
        "atk": 5,
        "defs": 0,
        "argent": 0,
        "xp": 0,
        "niv": 0
    }
    return heros


def affichHeros(heros: Heros) -> None:
    """Affiche les statistiques du héros
    
    Args:
        heros: le héros
    
    Returns:
        None
    """
    
    print(f"--- Statistiques du Héros ---\nNom: {heros["nom"]}\nSanté: {heros["pv"]}/{heros["pvMax"]}\nAttaque: {heros["atk"]}\nDéfense: {heros["defs"]}\nArgent: {heros["argent"]}\nExpérience: {heros["xp"]}\nNiveau: {heros["niv"]}")