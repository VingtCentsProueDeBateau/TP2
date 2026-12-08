import numpy as np
import numpy.typing as npt

def indiceDans(tab: npt.NDArray[np.int_] | list[int], val: int) -> int:
    valide: int = 0
    for i in range(len(tab)):
        if tab[i] == val:
            valide = 1
        else:
            valide = -1
    return valide