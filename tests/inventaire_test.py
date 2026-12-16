import io
from unittest.mock import patch
from lib.heros import creerHeros
from lib.inventaire import (
    affichInv,
    bonusAtk,
    bonusDefs,
    creerInv,
    ouvrirInventaire,
    potion,
)
from lib.typesCustom import Heros, Inventaire, Partie


def test_creerInventaire_et_bonus() -> None:
    """Vérifie la création et le calcul des bonus d'équipement."""
    inv: Inventaire = {"tete": 2, "torse": 1, "jambes": 2, "arme": 3, "potionSante": 0}
    assert bonusAtk(inv) == 3
    assert bonusDefs(inv) == 5

    invDepart: Inventaire = creerInv()
    assert invDepart["tete"] == 0
    assert invDepart["arme"] == 0


def test_potion() -> None:
    heros: Heros = creerHeros("Joe")
    heros["pv"] = 15
    inv: Inventaire = {"tete": 0, "torse": 0, "jambes": 0, "arme": 0, "potionSante": 1}
    assert potion(heros, inv) is True
    assert heros["pv"] == 20
    assert inv["potionSante"] == 0
    assert potion(heros, inv) is False


def test_afficher_et_ouvrirInventaire() -> None:
    heros: Heros = creerHeros("Joe")
    heros["pv"] = 10
    inv: Inventaire = {"tete": 1, "torse": 0, "jambes": 0, "arme": 2, "potionSante": 1}
    partie: Partie = {
        "heros": heros,
        "stats": {"enemisVaincus": 0, "bossVaincus": False},
        "inventaire": inv,
    }
    sortie: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortie):
        affichInv(inv)
    assert "Arme" in sortie.getvalue()

    with patch("builtins.input", return_value="o"):
        with patch("sys.stdout", new_callable=io.StringIO):
            ouvrirInventaire(partie)
    assert heros["pv"] == 20
    assert inv["potionSante"] == 0
