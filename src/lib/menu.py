import lib.optionsTexte as txt

def indiceDans(liste: list[str], val: str) -> int:
    """Fouille séquentielle, détermine si la valeur entrée est dans la liste
    
    Args:
        liste: liste à fouiller en STRING
        val: la valeur à fouiller dans le tableau en STRING
    
    Returns:
        indice: indice de la valeur dans la liste, ou -1
    """
    
    indice: int = -1
    i: int = 0
    while i < len(liste) and indice == -1:
        if liste[i] == val:
            indice = i
        i += 1
    return indice


def demanderChoix(question: str, choix: list[str]) -> str:
    """Demande et valide un choix au joueur
    
    Args:
        question: la question posée au joeur
        choix: liste des réponses acceptées
    
    Returns:
        reponse: le choix saisi une fois validé
    """
    
    reponse: str
    reponse = input(f"{question} ").strip().lower()
    
    while indiceDans(choix, reponse) == -1:
        affichErr("Choix invalide. Veuillez réessayer.")
        reponse = input(f"{question} ").strip().lower()
    return reponse


def affichSucces(mess: str) -> None:
    """Affiche le message entré en bleu
    
    Args:
        mess: le message
    
    Returns:
        None
    """
    
    print(f"{txt.BLEU}{mess}{txt.RESET}")


def affichErr(mess: str) -> None:
    """Affiche le message entré en rouge
    
    Args:
        mess: le message
    
    Returns:
        None
    """
    
    print(f"{txt.ROUGE}{mess}{txt.RESET}")