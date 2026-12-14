import numpy as np
import numpy.typing as npt

def indiceDans(tab: npt.NDArray[np.int_] | list[int], val: int) -> int:
    """Fouille séquentielle, détermine si la valeur entrée est dans le tableau ou la liste
    
    Args:
        tab: tableau ou liste à fouiller
        val: la valeur/l'indice à fouiller dans le tableau
    
    Returns:
        valide: booléen
    """
    
    valide: int = 0
    for i in range(len(tab)):
        if tab[i] == val:
            valide = 1
        else:
            valide = -1
    return valide