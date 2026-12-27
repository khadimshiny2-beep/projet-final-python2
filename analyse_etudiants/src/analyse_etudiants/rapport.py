"""Génération des rapports texte."""

import os

from .analyse import resume_cours, resume_etudiants, resume_global
from .chargement import charger_cours, charger_etudiants, charger_notes


def formater_rapport_global(resume):
    """Fabrique le texte du rapport global à partir du dictionnaire de resume_global."""
    texte = "RAPPORT GLOBAL\n==============\n"
    texte += "Étudiants           : " + str(resume["nb_etudiants"]) + "\n"
    texte += "Cours               : " + str(resume["nb_cours"]) + "\n"
    texte += "Notes enregistrées  : " + str(resume["nb_notes"]) + "\n"
    texte += "Notes évaluées      : " + str(resume["nb_evalues"]) + "\n"
    texte += "Moyenne générale    : " + format(resume["moyenne"], ".2f") + "\n"
    texte += "Taux de réussite    : " + format(resume["taux_reussite"], ".2f") + " %\n"
    return texte


def formater_rapport_cours(ligne):
    """Fabrique le texte du rapport d'un cours à partir d'une ligne de resume_cours."""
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
    return texte


def ecrire_texte(chemin, texte):
    """Écrit le texte dans le fichier chemin, en créant le dossier parent si besoin."""
    dossier = os.path.dirname(chemin)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(texte)


def formater_rapport_etudiant(ligne):
    """Fabrique le texte du rapport d'un étudiant à partir d'une ligne de resume_etudiants."""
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


def generer_rapports(notes, etudiants, cours, dossier_sortie):
    """Génère le rapport global, les rapports par cours et par étudiant.

    Retourne le nombre de fichiers écrits dans chaque catégorie.
    """
    # rapport global
    resume = resume_global(notes, etudiants, cours)
    chemin_global = os.path.join(dossier_sortie, "rapport_global.txt")
    ecrire_texte(chemin_global, formater_rapport_global(resume))

    # rapports par cours
    table_cours = resume_cours(notes, cours)
    for _, ligne in table_cours.iterrows():
        chemin = os.path.join(dossier_sortie, "cours", ligne["code_cours"] + ".txt")
        ecrire_texte(chemin, formater_rapport_cours(ligne))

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


def executer(dossier_donnees, dossier_sortie):
    # chargement des 3 tables
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    print("Chargement terminé :", len(etudiants), "étudiants,", len(cours), "cours")

    # génération des rapports
    resultat = generer_rapports(notes, etudiants, cours, dossier_sortie)
    print("Rapports écrits dans", dossier_sortie, ":", resultat)
