"""Verrou facultatif : empêche Claude de modifier autre chose que les docstrings.

Ce script est un hook PreToolUse de Claude Code. Il est désactivé par défaut.
Pour l'activer, renommez `.claude/settings.json.off` en `.claude/settings.json`,
puis ouvrez une nouvelle conversation dans Claude Code.

Dans le projet, Claude peut seulement ajouter, modifier ou retirer une
docstring dans un fichier `.py` existant. Toute autre modification (code,
commentaire, ligne vide, création de fichier, fichier fourni) est bloquée.
Les fichiers à l'extérieur du projet ne sont pas touchés par ce verrou.
"""

import ast
import json
import os
import sys
from pathlib import Path

FICHIERS_FOURNIS: list[str] = ["src/lib/sauvegarde.py"]

MESSAGE_REFUS: str = (
    "Verrou du projet : dans ce projet, tu peux seulement ajouter, modifier ou "
    "retirer une docstring dans un fichier .py existant, sans toucher aux "
    "autres lignes (code, signature, commentaires, lignes vides). "
    "Affiche plutôt ta proposition dans la conversation, pour que l'étudiant "
    "la transcrive lui-même."
)


def lignesDesDocstrings(arbre: ast.Module) -> set[int]:
    """Retourne les numéros des lignes occupées par les docstrings.

    Args:
        arbre: L'arbre syntaxique du fichier.

    Returns:
        Les numéros de ligne (à partir de 1) des docstrings du module, des
        classes et des fonctions.
    """
    lignes: set[int] = set()
    for noeud in ast.walk(arbre):
        if isinstance(noeud, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if noeud.body:
                premier: ast.stmt = noeud.body[0]
                if (
                    isinstance(premier, ast.Expr)
                    and isinstance(premier.value, ast.Constant)
                    and isinstance(premier.value.value, str)
                ):
                    fin: int = premier.end_lineno or premier.lineno
                    lignes.update(range(premier.lineno, fin + 1))
    return lignes


def retirerDocstrings(arbre: ast.Module) -> str:
    """Retourne une représentation de l'arbre sans ses docstrings.

    Args:
        arbre: L'arbre syntaxique du fichier. Il est modifié.

    Returns:
        La représentation textuelle de l'arbre, sans numéros de ligne.
    """
    for noeud in ast.walk(arbre):
        if isinstance(noeud, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if (
                noeud.body
                and isinstance(noeud.body[0], ast.Expr)
                and isinstance(noeud.body[0].value, ast.Constant)
                and isinstance(noeud.body[0].value.value, str)
            ):
                noeud.body = noeud.body[1:]
    return ast.dump(arbre)


def seulementDocstrings(avant: str, apres: str) -> bool:
    """Indique si deux versions d'un fichier diffèrent seulement par les docstrings.

    Le code doit être identique une fois les docstrings retirées, et chaque
    ligne hors des docstrings doit rester identique, y compris les
    commentaires et les lignes vides.

    Args:
        avant: Le contenu actuel du fichier.
        apres: Le contenu après la modification proposée.

    Returns:
        True si seules des docstrings changent, sinon False.
    """
    resultat: bool = False
    arbreAvant: ast.Module | None = None
    arbreApres: ast.Module | None = None
    try:
        arbreAvant = ast.parse(avant)
        arbreApres = ast.parse(apres)
    except SyntaxError:
        pass  # Un fichier qui ne compile pas ne peut pas être vérifié : refus.
    if arbreAvant is not None and arbreApres is not None:
        docAvant: set[int] = lignesDesDocstrings(arbreAvant)
        docApres: set[int] = lignesDesDocstrings(arbreApres)
        lignesAvant: list[str] = [
            ligne for numero, ligne in enumerate(avant.splitlines(), 1) if numero not in docAvant
        ]
        lignesApres: list[str] = [
            ligne for numero, ligne in enumerate(apres.splitlines(), 1) if numero not in docApres
        ]
        resultat = (
            lignesAvant == lignesApres
            and retirerDocstrings(arbreAvant) == retirerDocstrings(arbreApres)
        )
    return resultat


def appliquerRemplacements(contenu: str, remplacements: list[dict[str, object]]) -> str | None:
    """Applique les remplacements d'un outil Edit ou MultiEdit.

    Args:
        contenu: Le contenu actuel du fichier.
        remplacements: Les remplacements (old_string, new_string, replace_all).

    Returns:
        Le nouveau contenu, ou None si un texte à remplacer est introuvable.
    """
    resultat: str | None = contenu
    for remplacement in remplacements:
        ancien: str = str(remplacement.get("old_string", ""))
        nouveau: str = str(remplacement.get("new_string", ""))
        if resultat is not None:
            if ancien == "" or ancien not in resultat:
                resultat = None
            elif remplacement.get("replace_all"):
                resultat = resultat.replace(ancien, nouveau)
            else:
                resultat = resultat.replace(ancien, nouveau, 1)
    return resultat


def estPermis(entree: dict[str, object], projet: Path) -> bool:
    """Indique si la modification demandée par Claude est permise.

    Args:
        entree: Les données du hook reçues de Claude Code.
        projet: Le dossier du projet.

    Returns:
        True si la modification est hors du projet ou ne touche que des
        docstrings, sinon False.
    """
    permis: bool = False
    outil: str = str(entree.get("tool_name", ""))
    parametres: dict[str, object] = entree.get("tool_input") or {}  # type: ignore[assignment]
    chemin: str = str(parametres.get("file_path") or parametres.get("notebook_path") or "")
    fichier: Path = Path(chemin)
    if not fichier.is_absolute():
        fichier = Path(str(entree.get("cwd") or projet)) / fichier
    fichier = fichier.resolve()

    if not fichier.is_relative_to(projet):
        permis = True
    elif (
        outil in ("Edit", "MultiEdit", "Write")
        and fichier.suffix == ".py"
        and fichier.is_file()
        and fichier.relative_to(projet).as_posix() not in FICHIERS_FOURNIS
    ):
        avant: str = fichier.read_text(encoding="utf-8")
        apres: str | None = None
        match outil:
            case "Edit":
                apres = appliquerRemplacements(avant, [parametres])
            case "MultiEdit":
                apres = appliquerRemplacements(avant, list(parametres.get("edits") or []))  # type: ignore[arg-type]
            case _:
                apres = str(parametres.get("content", ""))
        permis = apres is not None and seulementDocstrings(avant, apres)
    return permis


def main() -> None:
    """Lit la demande de Claude Code et la bloque si elle n'est pas permise."""
    projet: Path = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()
    permis: bool = False
    try:
        entree: dict[str, object] = json.load(sys.stdin)
        permis = estPermis(entree, projet)
    except Exception as erreur:  # Le verrou bloque au moindre doute.
        print(f"Verrou du projet : vérification impossible ({erreur}).", file=sys.stderr)
    if not permis:
        print(MESSAGE_REFUS, file=sys.stderr)
    sys.exit(0 if permis else 2)


main()
