#import io
#import pytest
import lib.heros as heros

def testvaliderNom() -> None:
    assert heros.validerNom("") == False
    assert heros.validerNom("a") == False
    assert heros.validerNom("abcdefghijklmnopqrstuvwxyz") == False
    assert heros.validerNom("-abcdef") == False
    assert heros.validerNom("àâbgé") == False
    assert heros.validerNom("A123B456") == False
    assert heros.validerNom("allo") == True
    assert heros.validerNom("joe-blow") == True
    assert heros.validerNom("Jean 2") == True