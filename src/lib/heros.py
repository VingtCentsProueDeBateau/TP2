import couleurs as co

def validerNom(nom: str) -> bool:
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


def creerHeros(nom: str) -> dict[str, str | int]:
    """
    Crée le héros avec son nom et ses stats
    
    Args: nom (str)
    Returns: hero (dict)
    """
    
    heros: dict[str, str | int]
    heros = {"nom": nom, "pv": 20, "pvMax": 20, "atk": 5, "defs": 0, "argent": 0}
    
    return heros


def majStats(nom: str, pv: int, pvMax: int, atk: int, defs: int, argent: int) -> dict[str, str | int]:
    """
    Prend les nouvelles statistiques du héros et met à jour le dictionnaire sans devoir charger la création du héros à chaque fois
    
    Args: statistiques héros (nom: str, pv: int, pvMax: int, atk: int, defs: int, argent: int)
    Returns: heros (dict)
    """
    
    heros: dict[str, str | int]
    heros = {"nom": "", "pv": 0, "pvMax": 0, "atk": 0, "defs": 0, "argent": 0}
    heros["nom"] = nom
    heros["pv"] = pv
    heros["pvMax"] = pvMax
    heros["atk"] = atk
    heros["defs"] = defs
    heros["argent"] = argent # plus efficace que de créer un dict "stats"
    
    return heros


def afficherHeros(stats: dict[str, str | int]) -> str:
    """
    Affiche les statistiques du héros 
    
    Args:
    Returns:
    """
    stats = majStats()
    print(f"Statistiques du héros\nNom:")