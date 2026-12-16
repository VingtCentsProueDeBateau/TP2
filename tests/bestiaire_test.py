import io
from unittest.mock import patch
from lib.bestiaire import (
    affichBestiaire,
    enemiAleatoire,
    enemiFavorise,
    enemiParIndice,
    enemiParNom,
)
from lib.typesCustom import Enemi


def test_enemiParNom() -> None:
    slime: Enemi | None = enemiParNom("Slime")
    assert slime is not None
    assert slime["nom"] == "Slime"
    slime["pv"] = 0
    slime2: Enemi | None = enemiParNom("Slime")
    assert slime2 is not None
    assert slime2["pv"] == 10
    assert enemiParNom("Banane") is None


def test_enemiParIndice() -> None:
    premier: Enemi | None = enemiParIndice(0)
    assert premier is not None
    assert premier["nom"] == "Slime"
    assert enemiParIndice(99) is None


def test_enemiAleatoire_et_favorise() -> None:
    m: Enemi = enemiAleatoire()
    assert "nom" in m

    nbSlimes: int = 0
    i: int = 0
    while i < 100:
        if enemiFavorise("Slime")["nom"] == "Slime":
            nbSlimes += 1
        i += 1
    assert nbSlimes >= 35

    autre: Enemi = enemiFavorise("Licorne")
    assert "nom" in autre


def test_affichBestiaire() -> None:
    sortie: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortie):
        affichBestiaire()
    texte: str = sortie.getvalue()
    assert "Slime" in texte
    assert "Zombie" in texte