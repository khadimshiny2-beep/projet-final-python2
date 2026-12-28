"""Chargement et validation des fichiers CSV de données.

Chaque fonction lit un fichier CSV depuis un dossier de données et vérifie
que les colonnes attendues sont présentes, avec des messages d'erreur clairs
en cas de fichier introuvable ou incomplet.
"""

import os

import pandas as pd

_COLONNES_ETUDIANTS = (
    "id_etudiant",
    "matricule",
    "prenom",
    "nom",
    "genre",
    "cohorte",
    "email",
)

_COLONNES_COURS = (
    "id_cours",
    "code_cours",
    "nom_cours",
    "credits",
    "semestre",
)

_COLONNES_NOTES = (
    "id_note",
    "id_etudiant",
    "id_cours",
    "controle_continu",
    "note_examen",
    "note_finale",
    "statut",
)


def _charger_csv(
    dossier_donnees: str | os.PathLike[str],
    nom_fichier: str,
    colonnes_obligatoires: tuple[str, ...],
) -> pd.DataFrame:
    """Charge un fichier CSV et vérifie ses colonnes obligatoires.

    Args:
        dossier_donnees: Dossier contenant le fichier CSV.
        nom_fichier: Nom du fichier à charger (par exemple ``notes.csv``).
        colonnes_obligatoires: Noms des colonnes qui doivent être présentes.

    Returns:
        Le DataFrame lu depuis le fichier CSV.

    Raises:
        FileNotFoundError: Si le fichier n'existe pas dans le dossier.
        ValueError: Si le fichier est vide, mal formé ou s'il manque une
            colonne obligatoire.
    """
    dossier = os.fspath(dossier_donnees)
    chemin = os.path.join(dossier, nom_fichier)
    if not os.path.isfile(chemin):
        raise FileNotFoundError(
            f"Fichier de données introuvable : {chemin}. "
            f"Vérifiez que le dossier '{dossier}' contient bien {nom_fichier}."
        )
    try:
        table = pd.read_csv(chemin)
    except pd.errors.EmptyDataError as erreur:
        raise ValueError(f"Le fichier de données est vide : {chemin}.") from erreur
    except pd.errors.ParserError as erreur:
        raise ValueError(
            f"Le fichier de données est mal formé : {chemin} ({erreur})."
        ) from erreur

    colonnes_manquantes = [
        colonne for colonne in colonnes_obligatoires if colonne not in table.columns
    ]
    if colonnes_manquantes:
        raise ValueError(
            f"Colonnes obligatoires manquantes dans {chemin} : "
            f"{', '.join(colonnes_manquantes)}."
        )
    return table


def charger_etudiants(dossier_donnees: str | os.PathLike[str]) -> pd.DataFrame:
    """Charge le fichier ``etudiants.csv``.

    Args:
        dossier_donnees: Dossier contenant ``etudiants.csv``.

    Returns:
        Un DataFrame avec une ligne par étudiant.

    Raises:
        FileNotFoundError: Si ``etudiants.csv`` est introuvable.
        ValueError: Si le fichier est vide, mal formé ou s'il manque une
            colonne obligatoire.
    """
    return _charger_csv(dossier_donnees, "etudiants.csv", _COLONNES_ETUDIANTS)


def charger_cours(dossier_donnees: str | os.PathLike[str]) -> pd.DataFrame:
    """Charge le fichier ``cours.csv``.

    Args:
        dossier_donnees: Dossier contenant ``cours.csv``.

    Returns:
        Un DataFrame avec une ligne par cours.

    Raises:
        FileNotFoundError: Si ``cours.csv`` est introuvable.
        ValueError: Si le fichier est vide, mal formé ou s'il manque une
            colonne obligatoire.
    """
    return _charger_csv(dossier_donnees, "cours.csv", _COLONNES_COURS)


def charger_notes(dossier_donnees: str | os.PathLike[str]) -> pd.DataFrame:
    """Charge le fichier ``notes.csv``.

    Les absents sont conservés avec une ``note_finale`` vide, ce qui permet
    de les distinguer des notes évaluées.

    Args:
        dossier_donnees: Dossier contenant ``notes.csv``.

    Returns:
        Un DataFrame avec une ligne par note.

    Raises:
        FileNotFoundError: Si ``notes.csv`` est introuvable.
        ValueError: Si le fichier est vide, mal formé ou s'il manque une
            colonne obligatoire.
    """
    return _charger_csv(dossier_donnees, "notes.csv", _COLONNES_NOTES)
