import io
from unittest.mock import patch
from lib.heros import creerHeros
from lib.experience import gagnerXp, niveauUp, xpReq
from lib.typesCustom import Heros


def test_xpRequis() -> None:
    assert xpReq(0) == 20
    assert xpReq(1) == 100
    assert xpReq(3) == 300


def test_monterNiveau() -> None:
    heros: Heros = creerHeros("Joe")
    heros["pv"] = 5
    with patch("sys.stdout", new_callable=io.StringIO):
        niveauUp(heros)
    assert heros["niv"] == 1
    assert heros["pvMax"] == 24
    assert heros["pv"] == 24
    assert heros["atk"] == 6
    assert heros["defs"] == 1


def test_gagnerXp() -> None:
    heros: Heros = creerHeros("Joe")
    with patch("sys.stdout", new_callable=io.StringIO):
        assert gagnerXp(heros, 0) == 0
        assert gagnerXp(heros, 165) == 2
    assert heros["niv"] == 2
    assert heros["xp"] == 45