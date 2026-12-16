import io
from unittest.mock import patch
from lib.heros import affichHeros, creerHeros, demanderNom, validerNom
from lib.typesCustom import Heros


def test_validerNom() -> None:
    assert validerNom("Joe") is True
    assert validerNom("Joe-Blow") is True
    assert validerNom("A") is False
    assert validerNom("RU487") is False
    assert validerNom("-Blow") is False
    assert validerNom("") is False
    assert validerNom("vinraymi") is False
    assert validerNom("SalutMonNomEstMonsieurExsudation") is False
    


def test_demanderNom() -> None:
    with patch("builtins.input", side_effect=["A", "RU487", "Joe"]):
        with patch("sys.stdout", new_callable=io.StringIO):
            assert demanderNom() == "Joe"


def test_creerHeros() -> None:
    heros: Heros = creerHeros("Joe")
    assert heros["nom"] == "Joe"
    assert heros["pv"] == 20
    assert heros["pvMax"] == 20
    assert heros["atk"] == 5
    assert heros["defs"] == 0
    assert heros["argent"] == 0
    assert heros["xp"] == 0
    assert heros["niv"] == 0


def test_afficherHeros() -> None:
    heros: Heros = creerHeros("Joe")
    heros["pv"] = 12
    sortie: io.StringIO = io.StringIO()
    with patch("sys.stdout", sortie):
        affichHeros(heros)
    texte: str = sortie.getvalue()
    assert "Joe" in texte
    assert "12/20" in texte
    assert "Attaque: 5" in texte
    assert "Défense: 0" in texte
    assert "Argent: 0" in texte