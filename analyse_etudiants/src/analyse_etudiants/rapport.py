"""Génération des rapports texte à partir des résumés calculés."""

import os

import pandas as pd

from .analyse import (
    meilleurs_etudiants,
    resume_cours,
    resume_etudiants,
    resume_global,
)
from .chargement import charger_cours, charger_etudiants, charger_notes


def formater_rapport_global(resume: dict[str, int | float]) -> str:
    """Fabrique le texte du rapport global.

    Args:
        resume: Dictionnaire retourné par ``resume_global``.

    Returns:
        Le texte du rapport global, prêt à être écrit dans un fichier.
    """
    texte = "RAPPORT GLOBAL\n==============\n"
    texte += "Étudiants           : " + str(resume["nb_etudiants"]) + "\n"
    texte += "Cours               : " + str(resume["nb_cours"]) + "\n"
    texte += "Notes enregistrées  : " + str(resume["nb_notes"]) + "\n"
    texte += "Notes évaluées      : " + str(resume["nb_evalues"]) + "\n"
    texte += "Moyenne générale    : " + format(resume["moyenne"], ".2f") + "\n"
    texte += "Médiane             : " + format(resume["mediane"], ".2f") + "\n"
    texte += "Écart-type          : " + format(resume["ecart_type"], ".2f") + "\n"
    texte += "Taux de réussite    : " + format(resume["taux_reussite"], ".2f") + " %\n"
    return texte


def formater_rapport_cours(
    ligne: pd.Series, meilleurs: pd.DataFrame | None = None
) -> str:
    """Fabrique le texte du rapport d'un cours.

    Args:
        ligne: Une ligne du DataFrame retourné par ``resume_cours``.
        meilleurs: Table retournée par ``meilleurs_etudiants`` pour ce
            cours. Si elle est fournie, elle est affichée sous les
            statistiques ; ``None`` n'ajoute pas cette section.

    Returns:
        Le texte du rapport du cours. Les statistiques valent ``n/a``
        lorsqu'aucune note n'a été évaluée pour ce cours ; la section des
        meilleurs étudiants indique ``aucun`` si la table est vide.
    """
    texte = "RAPPORT DU COURS " + ligne["code_cours"] + "\n"
    texte += "Nom                 : " + ligne["nom_cours"] + "\n"
    texte += "Étudiants évalués   : " + str(int(ligne["nb_evalues"])) + "\n"
    if ligne["nb_evalues"] == 0:
        texte += "Moyenne             : n/a\n"
        texte += "Taux de réussite    : n/a %\n"
        texte += "Meilleure note      : n/a\n"
        texte += "Moins bonne note    : n/a\n"
    else:
        texte += "Moyenne             : " + format(ligne["moyenne"], ".2f") + "\n"
        texte += "Taux de réussite    : " + format(ligne["taux_reussite"], ".2f") + " %\n"
        texte += "Meilleure note      : " + format(ligne["meilleure"], ".2f") + "\n"
        texte += "Moins bonne note    : " + format(ligne["pire"], ".2f") + "\n"

    if meilleurs is not None:
        if meilleurs.empty:
            texte += "\nMeilleurs étudiants : aucun\n"
        else:
            texte += "\nMeilleurs étudiants :\n"
            for rang, (_, etudiant) in enumerate(meilleurs.iterrows(), start=1):
                texte += (
                    f"  {rang}. {etudiant['matricule']} - "
                    f"{etudiant['nom_complet']} : "
                    f"{format(etudiant['note_finale'], '.2f')}\n"
                )
    return texte


def ecrire_texte(chemin: str | os.PathLike[str], texte: str) -> None:
    """Écrit un texte dans un fichier UTF-8.

    Le dossier parent est créé s'il n'existe pas encore.

    Args:
        chemin: Chemin du fichier à écrire.
        texte: Contenu texte à écrire.

    Returns:
        ``None``.

    Raises:
        OSError: Si le fichier ne peut pas être créé ou écrit.
    """
    dossier = os.path.dirname(os.fspath(chemin))
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(texte)


def formater_rapport_etudiant(ligne: pd.Series) -> str:
    """Fabrique le texte du rapport d'un étudiant.

    Args:
        ligne: Une ligne du DataFrame retourné par ``resume_etudiants``.

    Returns:
        Le texte du rapport de l'étudiant. La moyenne vaut ``n/a`` si
        l'étudiant n'a aucune note évaluée.
    """
    texte = "RAPPORT DE " + ligne["nom_complet"] + "\n"
    texte += "Matricule           : " + ligne["matricule"] + "\n"
    texte += "Cohorte             : " + ligne["cohorte"] + "\n"
    texte += "Cours évalués       : " + str(int(ligne["nb_cours"])) + "\n"
    texte += "Cours validés       : " + str(int(ligne["nb_valides"])) + "\n"
    if ligne["nb_cours"] == 0:
        texte += "Moyenne générale    : n/a\n"
    else:
        texte += "Moyenne générale    : " + format(ligne["moyenne"], ".2f") + "\n"
    return texte


def generer_rapports(
    notes: pd.DataFrame,
    etudiants: pd.DataFrame,
    cours: pd.DataFrame,
    dossier_sortie: str | os.PathLike[str],
) -> dict[str, int]:
    """Génère tous les rapports texte dans un dossier de sortie.

    Args:
        notes: Table des notes.
        etudiants: Table des étudiants.
        cours: Table des cours.
        dossier_sortie: Dossier où écrire les rapports.

    Returns:
        Le nombre de fichiers écrits dans chaque catégorie, par exemple
        ``{"global": 1, "cours": 7, "etudiants": 40}``.

    Raises:
        ValueError: Si aucune note n'est évaluée (taux global impossible).
        OSError: Si un fichier de rapport ne peut pas être écrit.
    """
    dossier_sortie = os.fspath(dossier_sortie)

    # rapport global
    resume = resume_global(notes, etudiants, cours)
    chemin_global = os.path.join(dossier_sortie, "rapport_global.txt")
    ecrire_texte(chemin_global, formater_rapport_global(resume))

    # rapports par cours
    table_cours = resume_cours(notes, cours)
    for _, ligne in table_cours.iterrows():
        chemin = os.path.join(dossier_sortie, "cours", ligne["code_cours"] + ".txt")
        classement = meilleurs_etudiants(
            notes, etudiants, cours, int(ligne["id_cours"])
        )
        ecrire_texte(chemin, formater_rapport_cours(ligne, classement))

    # rapports par étudiant
    table_etudiants = resume_etudiants(notes, etudiants, cours)
    for _, ligne in table_etudiants.iterrows():
        chemin = os.path.join(dossier_sortie, "etudiants", ligne["matricule"] + ".txt")
        ecrire_texte(chemin, formater_rapport_etudiant(ligne))

    return {
        "global": 1,
        "cours": len(table_cours),
        "etudiants": len(table_etudiants),
    }


def executer(
    dossier_donnees: str | os.PathLike[str],
    dossier_sortie: str | os.PathLike[str],
) -> None:
    """Charge les données et génère les rapports.

    Args:
        dossier_donnees: Dossier contenant ``etudiants.csv``, ``cours.csv``
            et ``notes.csv``.
        dossier_sortie: Dossier où écrire les rapports.

    Returns:
        ``None``.

    Raises:
        FileNotFoundError: Si un fichier de données est introuvable.
        ValueError: Si un fichier de données est invalide ou si aucune note
            n'est évaluée.
        OSError: Si un fichier de rapport ne peut pas être écrit.
    """
    dossier_sortie = os.fspath(dossier_sortie)

    # chargement des 3 tables
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    print("Chargement terminé :", len(etudiants), "étudiants,", len(cours), "cours")

    # génération des rapports
    resultat = generer_rapports(notes, etudiants, cours, dossier_sortie)
    print("Rapports écrits dans", dossier_sortie, ":", resultat)
