"""Tests unitaires et d'integration du module analyse (Jalon 4).

Couvre calculer_note_finale, est_valide, taux_reussite, resume_cours,
resume_etudiants, et le defect du seuil de validation (note == 10.0).
"""

from pathlib import Path

import pandas as pd
import pytest

from analyse_etudiants.analyse import (
    calculer_note_finale,
    est_valide,
    taux_reussite,
    notes_evaluees,
    resume_cours,
    resume_etudiants,
)
from analyse_etudiants.chargement import charger_cours, charger_etudiants, charger_notes
from analyse_etudiants.rapport import (
    formater_rapport_cours,
    formater_rapport_etudiant,
    generer_rapports,
)

RACINE = Path(__file__).resolve().parents[1]
DONNEES = RACINE / "donnees"


# --- calculer_note_finale ---

@pytest.mark.parametrize("cc,examen,attendu", [
    (12.0, 14.0, 13.2),      # 0.4*12 + 0.6*14 = 13.2
    (0.0, 20.0, 12.0),       # cas limite : controle continu a 0
    (20.0, 0.0, 8.0),        # cas limite : examen a 0
    (10.0, 10.0, 10.0),      # note finale exactement 10
    (7.0, 10.0, 8.8),        # 0.4*7 + 0.6*10 = 8.8
    (13.33, 16.67, 15.33),   # arrondi a 2 decimales
])
def test_calculer_note_finale(cc, examen, attendu):
    assert calculer_note_finale(cc, examen) == attendu


@pytest.mark.parametrize("cc,examen,erreur", [
    ("12", 10, TypeError),
    (10, "15", TypeError),
    (True, 10, TypeError),
    (10, None, TypeError),
    (25.0, 10, ValueError),
    (10, -1.0, ValueError),
    (float("nan"), 10, ValueError),
    (10, float("nan"), ValueError),
])
def test_calculer_note_finale_erreurs(cc, examen, erreur):
    with pytest.raises(erreur):
        calculer_note_finale(cc, examen)


# --- est_valide ---

@pytest.mark.parametrize("note,attendu", [
    (10.0, True),            # LE cas limite : 10 est valide (>= seuil)
    (9.99, False),
    (0.0, False),
    (20.0, True),
    (15.0, True),
    (10.0000001, True),
])
def test_est_valide(note, attendu):
    assert est_valide(note) is attendu


@pytest.mark.parametrize("note,erreur", [
    ("10", TypeError),   # str vs float : comparaison interdite
    (None, TypeError),   # None vs float : comparaison interdite
    ([10], TypeError),   # liste vs float : comparaison interdite
])
def test_est_valide_erreurs(note, erreur):
    with pytest.raises(erreur):
        est_valide(note)


# --- taux_reussite ---

@pytest.mark.parametrize("notes,attendu", [
    ([10.0, 12.0, 15.0], 100.0),
    ([5.0, 8.0, 9.0], 0.0),
    ([10.0, 5.0, 15.0, 20.0], 75.0),  # 10.0 est desormais valide : 3/4
    ([0.0, 20.0, 10.0], 66.67),  # 2 valides sur 3
])
def test_taux_reussite(notes, attendu):
    assert round(taux_reussite(pd.Series(notes)), 2) == attendu


def test_taux_reussite_serie_vide():
    with pytest.raises(ValueError, match="vide"):
        taux_reussite(pd.Series([], dtype=float))


def test_est_valide_10_est_valide_non_regression():
    """Non-regression du defect du Jalon 4 : une note de 10.0 est valide."""
    assert est_valide(10.0) is True


# --- cours sans note (OPT201) et etudiant sans note (M26140) ---

def test_cours_sans_note_opt201_rapport_na(tmp_path):
    cours = charger_cours(DONNEES)
    notes = charger_notes(DONNEES)
    etudiants = charger_etudiants(DONNEES)

    table = resume_cours(notes, cours)
    opt201 = table[table["code_cours"] == "OPT201"].iloc[0]
    assert opt201["nb_evalues"] == 0
    assert pd.isna(opt201["taux_reussite"])
    assert "n/a" in formater_rapport_cours(opt201)

    # ecriture des rapports dans un dossier temporaire (tmp_path)
    dossier = tmp_path / "sorties"
    generer_rapports(notes, etudiants, cours, dossier)
    fichier = dossier / "cours" / "OPT201.txt"
    assert fichier.is_file()
    assert "n/a" in fichier.read_text(encoding="utf-8")


def test_etudiant_sans_note_m26140_rapport_na(tmp_path):
    etudiants = charger_etudiants(DONNEES)
    notes = charger_notes(DONNEES)
    cours = charger_cours(DONNEES)

    table = resume_etudiants(notes, etudiants, cours)
    m26140 = table[table["matricule"] == "M26140"].iloc[0]
    assert m26140["nb_cours"] == 0
    assert pd.isna(m26140["moyenne"])
    rapport = formater_rapport_etudiant(m26140)
    assert "Cours évalués       : 0" in rapport
    assert "Moyenne générale    : n/a" in rapport

    dossier = tmp_path / "sorties"
    generer_rapports(notes, etudiants, cours, dossier)
    fichier = dossier / "etudiants" / "M26140.txt"
    assert fichier.is_file()
    assert "n/a" in fichier.read_text(encoding="utf-8")


# --- revelation du defect / non-regression ---

def test_taux_reussite_global_egal_a_colonne_statut():
    """Le taux calcule doit coincider avec la colonne statut de notes.csv.

    AVANT correction : 58.03 % != 60.62 % (le test echoue et revele le defect).
    APRES correction : 60.62 % == 60.62 % (le test passe).
    """
    notes = charger_notes(DONNEES)
    evaluees = notes_evaluees(notes)
    calcule = round(taux_reussite(evaluees["note_finale"]), 2)
    ref = round(100 * (notes["statut"] == "admis").sum() / len(evaluees), 2)
    assert calcule == ref == 60.62
