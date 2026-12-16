import io
from unittest.mock import patch
from lib.combat import (
    affichBataille,
    calcDegat,
    bataille,
    copierEnemi,
    lancerCombat,
    enemiBoss,
)
from lib.heros import creerHeros
from lib.inventaire import creerInv
from lib.typesCustom import Heros, Inventaire, Enemi, Partie


def test_copierEnemi_et_boss() -> None:
    original: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    copie: Enemi = copierEnemi(original)
    copie["pv"] = 0
    assert original["pv"] == 10

    boss1: Enemi = enemiBoss()
    boss1["pv"] = 0
    boss2: Enemi = enemiBoss()
    assert boss2["pv"] > 0


def test_calcDegat() -> None:
    i: int = 0
    while i < 50:
        d1: int = calcDegat(5, 2)
        assert 1 <= d1 <= 4
        d2: int = calcDegat(2, 5)
        assert d2 == 1
        i += 1


def test_affichBataille() -> None:
    heros: Heros = creerHeros("Joe")
    heros["pv"] = 12
    slime: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    sortie: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortie):
        affichBataille(heros, slime)
    assert "Joe 12/20 PV vs Slime 10 PV" in sortie.getvalue()


def test_bataille_victoire_defaite_fuite() -> None:
    herosFort: Heros = creerHeros("Joe")
    herosFort["atk"] = 30
    inv: Inventaire = creerInv()
    slime: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    with patch("builtins.input", return_value="1"):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert bataille(herosFort, slime, inv) is True

    herosFaible: Heros = creerHeros("Joe")
    herosFaible["pv"] = 1
    herosFaible["atk"] = 1
    boss: Enemi = enemiBoss()
    with patch("builtins.input", return_value="1"):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert bataille(herosFaible, boss, inv) is False

    herosFuite: Heros = creerHeros("Joe")
    slime2: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    with patch("builtins.input", return_value="3"):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert bataille(herosFuite, slime2, inv) is False


def test_lancerCombat() -> None:
    heros: Heros = creerHeros("Joe")
    heros["atk"] = 30
    partie: Partie = {
        "heros": heros,
        "stats": {"enemisVaincus": 0, "bossVaincus": False},
        "inventaire": creerInv(),
    }
    slime: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    with patch("builtins.input", return_value="1"):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert lancerCombat(partie, slime) is True
    assert partie["heros"]["argent"] == 5
    assert partie["stats"]["enemisVaincus"] == 1

    slimeFuite: Enemi = {"nom": "Slime", "pv": 10, "pvMax": 10, "atk": 1, "defs": 0, "argent": 5, "xp": 5}
    with patch("builtins.input", return_value="3"):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert lancerCombat(partie, slimeFuite) is False
    assert partie["heros"]["argent"] == 5
    assert partie["stats"]["enemisVaincus"] == 1