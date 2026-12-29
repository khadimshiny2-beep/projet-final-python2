"""API publique du package : chargement des données, calculs et génération des rapports."""

from .analyse import (
    calculer_note_finale,
    est_valide,
    meilleurs_etudiants,
    notes_evaluees,
    resume_cours,
    resume_etudiants,
    resume_global,
    resume_notes,
    taux_reussite,
)
from .chargement import charger_cours, charger_etudiants, charger_notes
from .rapport import executer, generer_rapports

__all__ = [
    "calculer_note_finale",
    "charger_cours",
    "charger_etudiants",
    "charger_notes",
    "est_valide",
    "executer",
    "generer_rapports",
    "meilleurs_etudiants",
    "notes_evaluees",
    "resume_cours",
    "resume_etudiants",
    "resume_global",
    "resume_notes",
    "taux_reussite",
]
