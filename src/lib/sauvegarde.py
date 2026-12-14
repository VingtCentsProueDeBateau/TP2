"""
FICHIER FOURNI PAR L'ENSEIGNANT : ne pas modifier.

Sauvegarde et chargement d'une partie dans un fichier texte.

Format : une donnée par ligne, "section.cle=valeur" (ex. "heros.pv=12").
"""
import os
import re
from typing import cast

from lib.typesCustom import Partie


def sauvegarder(partie: Partie, nomFichier: str) -> None:
    """
    Écrit toutes les données de la partie dans le fichier, une par ligne.

    Args:
        partie (Partie): Les sections de la partie (heros, stats, etc.)
        nomFichier (str): Le chemin du fichier de sauvegarde
    """
    donnees: dict[str, dict[str, object]] = cast(dict[str, dict[str, object]], partie)
    section: str
    cle: str

    with open(nomFichier, "w", encoding="utf-8") as fichier:
        for section in donnees:
            for cle in donnees[section]:
                fichier.write(section + "." + cle + "=" + str(donnees[section][cle]) + "\n")


def convertirValeur(texte: str) -> int | bool | str:
    """
    Convertit une valeur lue du fichier dans son type d'origine.

    Args:
        texte (str): La valeur lue

    Returns:
        int | bool | str: Un entier, un booléen ou le texte tel quel
    """
    valeur: int | bool | str

    valeur = texte
    if texte.isdigit():
        valeur = int(texte)
    elif texte == "True":
        valeur = True
    elif texte == "False":
        valeur = False

    return valeur


def charger(nomFichier: str) -> Partie:
    """
    Lit une partie sauvegardée. Les lignes qui ne respectent pas le format sont ignorées.

    Args:
        nomFichier (str): Le chemin du fichier de sauvegarde

    Returns:
        Partie: Les sections de la partie, ou un dictionnaire vide si le fichier
        n'existe pas (à vérifier avec "if partie:" avant de l'utiliser)
    """
    partie: dict[str, dict[str, int | bool | str]] = {}
    ligne: str
    resultat: re.Match[str] | None
    section: str

    if os.path.isfile(nomFichier):
        with open(nomFichier, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                resultat = re.fullmatch(r"(\w+)\.(\w+)=(.*)", ligne.strip())
                if resultat is not None:
                    section = resultat.group(1)
                    if section not in partie:
                        partie[section] = {}
                    partie[section][resultat.group(2)] = convertirValeur(resultat.group(3))

    return cast(Partie, partie)
