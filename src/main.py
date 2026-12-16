from lib.bestiaire import affichBestiaire, enemiAleatoire
from lib.combat import lancerCombat, enemiBoss
from lib.heros import affichHeros, creerHeros, demanderNom
from lib.inventaire import creerInv, ouvrirInventaire
from lib.menu import affichErr, affichSucces, demanderChoix
from lib.experience import gagnerXp
from lib.sauvegarde import charger, sauvegarder
from lib.typesCustom import Heros, Enemi, Partie


def _explorer(partie: Partie) -> None:
    """Déclenche un combat contre un enemi aléatoire du bestiaire.

    Args:
        partie (Partie): Dictionnaire global de la partie.
    """
    
    enemi: Enemi = enemiAleatoire()
    victoire: bool = False

    print(f"Un {enemi['nom']} apparaît!")
    victoire = lancerCombat(partie, enemi)
    if victoire:
        gagnerXp(partie["heros"], enemi["xp"])


def jouerPartie(partie: Partie, cheminSauvegarde: str) -> str:
    """Exécute la boucle principale d'une partie jusqu'à la victoire, défaite ou abandon.

    Args:
        partie (Partie): Dictionnaire de l'état de la partie.
        cheminSauvegarde (str): Chemin du fichier de sauvegarde.

    Returns:
        str: 'victoire', 'defaite' ou 'abandon'.
    """
    
    resultat: str = ""
    choix: str = ""
    boss: Enemi
    victoireBoss: bool = False
    matchValide: bool = False

    while resultat == "":
        print("\n---Que voulez-vous faire?---")
        print("1: Explorer")
        print("2: Inventaire")
        print("3: Consulter le bestiaire")
        print("4: Affronter le boss")
        print("5: Voir le héros")
        print("6: Sauvegarder")
        print("7: Quitter la partie")

        choix = demanderChoix(
            "Votre choix:", ["1", "2", "3", "4", "5", "6", "7"]
        )
        while not matchValide:
            match choix:
                case "1":
                    _explorer(partie)
                    matchValide = True
                case "2":
                    ouvrirInventaire(partie)
                    matchValide = True
                case "3":
                    affichBestiaire()
                    matchValide = True
                case "4":
                    boss = enemiBoss()
                    print(f"Vous défiez {boss['nom']} !")
                    victoireBoss = lancerCombat(partie, boss)
                    if victoireBoss:
                        gagnerXp(partie["heros"], boss["xp"])
                    matchValide = True
                case "5":
                    affichHeros(partie["heros"])
                    matchValide = True
                case "6":
                    sauvegarder(partie, cheminSauvegarde)
                    affichSucces("Partie sauvegardée avec succès.")
                    matchValide = True
                case "7":
                    resultat = "abandon"
                    matchValide = True
                case _:
                    print("Veuillez entrer une valeur valide")

        if resultat == "":
            if partie["heros"]["pv"] <= 0:
                resultat = "defaite"
            elif partie["stats"]["bossVaincus"]:
                resultat = "victoire"

    return resultat


def _affichResume(partie: Partie, resultat: str) -> None:
    """Affiche un résumé de la partie
    
    Args:
        partie: dictionnaire de la partie en cours
        resultat: victoire ou défaite
    
    Returns:
        None
    """
    
    print("\n---Fin de partie---")
    if resultat == "victoire":
        affichSucces("VICTOIRE ! Vous avez vaincu le Dragon d'obsidienne !")
    elif resultat == "defaite":
        affichErr("DÉFAITE... Vos points de vie sont tombés à 0.")
    else:
        print("Vous avez quitté la partie en cours.")
    affichHeros(partie["heros"])
    print(f"enemis vaincus : {partie['stats']['enemisVaincus']}")


def _nouvellePartie() -> Partie:
    """Commence la nouvelle partie
    
    Args:
        None
    
    Returns:
        partie: dictionnaire de la partie
    """
    
    nom: str = demanderNom()
    heros: Heros = creerHeros(nom)
    partie: Partie = {
        "heros": heros,
        "stats": {
            "enemisVaincus": 0,
            "bossVaincus": False,
        },
        "inventaire": creerInv(),
    }

    affichSucces(f"Bienvenue, {heros['nom']}!")
    return partie


def main() -> None:
    """Sauvegarde en jeu
    
    Args:
        None
    
    Returns:
        None
    """
        
    cheminSauvegarde: str = "donnees/sauvegarde.txt"
    continuerProgramme: bool = True
    choixMenu: str = ""
    partie: Partie
    resultat: str = ""
    rejouer: str = ""

    while continuerProgramme:
        print("\n---Les Aventures du Jeu---\n1: Nouvelle partie\n2: Charger une partie\n3: Quitter")
        choixMenu = demanderChoix("-> Votre choix: ", ["1", "2", "3"])

        if choixMenu == "3":
            continuerProgramme = False
            print("Fermeture...")
        else:
            if choixMenu == "1":
                partie = _nouvellePartie()
            else:
                partie = charger(cheminSauvegarde)
                if not partie:
                    affichErr("Aucune sauvegarde trouvée ou fichier invalide.")

            if partie:
                resultat = jouerPartie(partie, cheminSauvegarde)
                _affichResume(partie, resultat)
                rejouer = demanderChoix("Rejouer?\n(O / N)", ["o", "n"])
                if rejouer == "n":
                    continuerProgramme = False
                    print("Fermeture...")


if __name__ == "__main__":
    main()