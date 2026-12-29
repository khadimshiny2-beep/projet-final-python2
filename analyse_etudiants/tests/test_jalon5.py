"""Tests des nouvelles fonctions du Jalon 5 (resume_notes, meilleurs_etudiants)."""

import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from analyse_etudiants import (
    charger_cours,
    charger_etudiants,
    charger_notes,
    generer_rapports,
    meilleurs_etudiants,
    resume_global,
    resume_notes,
)
from analyse_etudiants.rapport import formater_rapport_cours

RACINE = Path(__file__).resolve().parents[1]
DONNEES = RACINE / "donnees"


# --- resume_notes : valeurs calculees a la main ---

@pytest.mark.parametrize(
    "notes, moyenne, mediane, ecart_type",
    [
        # (8 + 12 + 16) / 3 = 12 ; mediane = 12
        # variance echantillon = ((-4)^2 + 0^2 + 4^2) / (3 - 1) = 32 / 2 = 16
        ([8.0, 12.0, 16.0], 12.0, 12.0, 4.0),
        # moyenne = 13 ; mediane = (12 + 14) / 2 = 13
        # variance echantillon = ((-3)^2 + (-1)^2 + 1^2 + 3^2) / 3 = 20 / 3
        ([10.0, 12.0, 14.0, 16.0], 13.0, 13.0, math.sqrt(20 / 3)),
        # moyenne = 10 ; mediane = 10 ; variance echantillon = 200 / 1 = 200
        ([0.0, 20.0], 10.0, 10.0, math.sqrt(200)),
    ],
)
def test_resume_notes_valeurs_calculees_a_la_main(
    notes, moyenne, mediane, ecart_type
):
    resultat = resume_notes(pd.Series(notes))
    assert resultat["moyenne"] == pytest.approx(moyenne)
    assert resultat["mediane"] == pytest.approx(mediane)
    assert resultat["ecart_type"] == pytest.approx(ecart_type)


def test_resume_notes_ignore_les_valeurs_vides():
    notes = pd.Series([8.0, None, 12.0, float("nan"), 16.0])
    resultat = resume_notes(notes)
    assert resultat["moyenne"] == pytest.approx(12.0)
    assert resultat["mediane"] == pytest.approx(12.0)
    assert resultat["ecart_type"] == pytest.approx(4.0)


@pytest.mark.parametrize(
    "notes",
    [
        pd.Series([], dtype=float),
        pd.Series([None, float("nan")], dtype=float),
    ],
)
def test_resume_notes_serie_vide(notes):
    with pytest.raises(ValueError, match="vide"):
        resume_notes(notes)


def test_resume_notes_une_seule_valeur_ecart_type_indefini():
    resultat = resume_notes(pd.Series([15.0]))
    assert resultat["moyenne"] == 15.0
    assert resultat["mediane"] == 15.0
    assert math.isnan(resultat["ecart_type"])


# --- meilleurs_etudiants ---

@pytest.fixture
def mini_donnees():
    etudiants = pd.DataFrame({
        "id_etudiant": [1, 2, 3, 4],
        "matricule": ["E1", "E2", "E3", "E4"],
        "prenom": ["Awa", "Baba", "Coumba", "Doudou"],
        "nom": ["Diop", "Fall", "Gueye", "Sarr"],
    })
    cours = pd.DataFrame({
        "id_cours": [10, 11],
        "code_cours": ["PY201", "OPT201"],
        "nom_cours": ["Python", "Option"],
    })
    notes = pd.DataFrame({
        "id_etudiant": [1, 2, 3, 4, 1],
        "id_cours": [10, 10, 10, 10, 11],
        "note_finale": [12.0, 18.0, 15.0, np.nan, np.nan],
    })
    return notes, etudiants, cours


def test_meilleurs_etudiants_classement_et_colonnes(mini_donnees):
    notes, etudiants, cours = mini_donnees
    resultat = meilleurs_etudiants(notes, etudiants, cours, 10, nombre=2)

    assert list(resultat.columns) == ["matricule", "nom_complet", "note_finale"]
    assert resultat["matricule"].tolist() == ["E2", "E3"]
    assert resultat["nom_complet"].tolist() == ["Baba Fall", "Coumba Gueye"]
    assert resultat["note_finale"].tolist() == [18.0, 15.0]


def test_meilleurs_etudiants_par_defaut_et_absents_ignores(mini_donnees):
    notes, etudiants, cours = mini_donnees
    resultat = meilleurs_etudiants(notes, etudiants, cours, 10)

    # 3 premiers parmi les 3 notes evaluees ; E4 (absent, note vide) est ignore
    assert resultat["matricule"].tolist() == ["E2", "E3", "E1"]
    assert resultat["note_finale"].tolist() == [18.0, 15.0, 12.0]


def test_meilleurs_etudiants_cours_sans_note_table_vide(mini_donnees):
    notes, etudiants, cours = mini_donnees
    resultat = meilleurs_etudiants(notes, etudiants, cours, 11)

    assert resultat.empty
    assert list(resultat.columns) == ["matricule", "nom_complet", "note_finale"]


def test_meilleurs_etudiants_cours_inexistant(mini_donnees):
    notes, etudiants, cours = mini_donnees
    with pytest.raises(ValueError, match="inexistant"):
        meilleurs_etudiants(notes, etudiants, cours, 999)


@pytest.mark.parametrize("nombre", [0, -1, -5])
def test_meilleurs_etudiants_nombre_non_positif(mini_donnees, nombre):
    notes, etudiants, cours = mini_donnees
    with pytest.raises(ValueError, match="strictement positif"):
        meilleurs_etudiants(notes, etudiants, cours, 10, nombre=nombre)


@pytest.mark.parametrize("nombre", [1.5, 2.0, "3", True, None])
def test_meilleurs_etudiants_nombre_non_entier(mini_donnees, nombre):
    notes, etudiants, cours = mini_donnees
    with pytest.raises(TypeError, match="entier"):
        meilleurs_etudiants(notes, etudiants, cours, 10, nombre=nombre)


# --- integration dans les rapports ---

def test_rapport_global_mediane_et_ecart_type(tmp_path):
    notes = charger_notes(DONNEES)
    etudiants = charger_etudiants(DONNEES)
    cours = charger_cours(DONNEES)

    stats = resume_global(notes, etudiants, cours)
    assert stats["mediane"] == pytest.approx(10.80)
    assert stats["ecart_type"] == pytest.approx(3.58, abs=0.01)

    generer_rapports(notes, etudiants, cours, tmp_path / "sorties")
    texte = (tmp_path / "sorties" / "rapport_global.txt").read_text(encoding="utf-8")
    assert "Médiane             : 10.80" in texte
    assert "Écart-type          : 3.58" in texte


def test_rapport_cours_affiche_meilleurs_etudiants(tmp_path):
    notes = charger_notes(DONNEES)
    etudiants = charger_etudiants(DONNEES)
    cours = charger_cours(DONNEES)

    generer_rapports(notes, etudiants, cours, tmp_path / "sorties")

    alg201 = (tmp_path / "sorties" / "cours" / "ALG201.txt").read_text(encoding="utf-8")
    assert "Meilleurs étudiants :\n" in alg201
    assert "1. M26138 - Khady Diop : 18.10" in alg201
    assert "2. M26109 - Pape Ndiaye : 16.40" in alg201
    assert "3. M26139 - Boubacar Samb : 16.10" in alg201

    opt201 = (tmp_path / "sorties" / "cours" / "OPT201.txt").read_text(encoding="utf-8")
    assert "n/a" in opt201
    assert "Meilleurs étudiants : aucun" in opt201


def test_formater_rapport_cours_avec_et_sans_classement():
    ligne = pd.Series({
        "code_cours": "PY201",
        "nom_cours": "Python",
        "nb_evalues": 2,
        "moyenne": 16.5,
        "taux_reussite": 100.0,
        "meilleure": 18.0,
        "pire": 15.0,
    })
    classement = pd.DataFrame({
        "matricule": ["E2", "E3"],
        "nom_complet": ["Baba Fall", "Coumba Gueye"],
        "note_finale": [18.0, 15.0],
    })
    texte = formater_rapport_cours(ligne, classement)
    assert "Meilleurs étudiants :\n" in texte
    assert "  1. E2 - Baba Fall : 18.00" in texte
    assert "  2. E3 - Coumba Gueye : 15.00" in texte

    # sans classement fourni, la section n'est pas ajoutee (compatibilite)
    assert "Meilleurs étudiants" not in formater_rapport_cours(ligne)
