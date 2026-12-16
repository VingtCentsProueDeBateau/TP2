import io
from unittest.mock import patch
from lib.optionsTexte import BLEU, ROUGE, RESET
from lib.menu import affichErr, affichSucces, demanderChoix, indiceDans


def test_indiceDans() -> None:
    assert indiceDans(["1", "2", "3"], "2") == 1
    assert indiceDans(["o", "n"], "z") == -1
    assert indiceDans([], "a") == -1


def test_demanderChoix_valide_et_casse() -> None:
    with patch("builtins.input", side_effect=["z", "O"]):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert demanderChoix("Rejouer? (O / N)", ["o", "n"]) == "o"

    with patch("builtins.input", side_effect=["4", "abc", "", "2"]):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert demanderChoix("Votre choix: ", ["1", "2", "3"]) == "2"


def test_affichSucces_et_affichErr() -> None:
    sortieSucces: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortieSucces):
        affichSucces("Bravo")
    assert sortieSucces.getvalue() == f"{BLEU}Bravo{RESET}\n"

    sortieErreur: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortieErreur):
        affichErr("Erreur")
    assert sortieErreur.getvalue() == f"{ROUGE}Erreur{RESET}\n"
