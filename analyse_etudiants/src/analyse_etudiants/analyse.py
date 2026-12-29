"""
Calculs statistiques sur les notes des étudiants.

Ce module regroupe les fonctions de calcul : note finale d'une évaluation,
validation d'une note, taux de réussite et résumés par étudiant, par cours
ou pour l'ensemble du bulletin.
"""

import math
import numbers

import numpy as np
import pandas as pd

SEUIL_VALIDATION = 10.0


def _valider_note(note: float, nom: str) -> float:
    """Vérifie qu'une note est un nombre réel compris entre 0 et 20.

    Args:
        note: Valeur à vérifier.
        nom: Nom de l'argument utilisé dans le message d'erreur.

    Returns:
        La note convertie en ``float``.

    Raises:
        TypeError: Si ``note`` n'est pas un nombre réel (ou est un booléen).
        ValueError: Si ``note`` est hors de l'intervalle [0, 20] ou vaut NaN.
    """
    if isinstance(note, bool) or not isinstance(note, numbers.Real):
        raise TypeError(
            f"{nom} doit être un nombre (int ou float), "
            f"reçu {type(note).__name__} : {note!r}."
        )
    valeur = float(note)
    if math.isnan(valeur):
        raise ValueError(f"{nom} ne peut pas être NaN (pas un nombre).")
    if not 0 <= valeur <= 20:
        raise ValueError(f"{nom} doit être compris entre 0 et 20, reçu {note!r}.")
    return valeur


def calculer_note_finale(controle_continu: float, examen: float) -> float:
    """Calcule la note finale à partir du contrôle continu et de l'examen.

    La note finale vaut 40 % du contrôle continu et 60 % de l'examen,
    arrondie à deux décimales.

    Args:
        controle_continu: Note de contrôle continu, nombre entre 0 et 20.
        examen: Note d'examen, nombre entre 0 et 20.

    Returns:
        La note finale arrondie à deux décimales.

    Raises:
        TypeError: Si une des notes n'est pas un nombre.
        ValueError: Si une des notes est hors de l'intervalle [0, 20].
    """
    controle_continu = _valider_note(controle_continu, "Le contrôle continu")
    examen = _valider_note(examen, "L'examen")
    return round(0.4 * controle_continu + 0.6 * examen, 2)


def est_valide(note: float) -> bool:
    """Indique si une note est valide au regard du seuil de validation.

    Args:
        note: Note à tester.

    Returns:
        ``True`` si la note est valide, ``False`` sinon.
    """
    return note >= SEUIL_VALIDATION


def taux_reussite(notes_finales: pd.Series) -> float:
    """Calcule le pourcentage de notes validées dans une série.

    Args:
        notes_finales: Série de notes finales (sans valeurs manquantes).

    Returns:
        Le taux de réussite en pourcentage, entre 0 et 100.

    Raises:
        ValueError: Si la série est vide.
    """
    if len(notes_finales) == 0:
        raise ValueError(
            "La série des notes finales est vide : "
            "le taux de réussite ne peut pas être calculé."
        )
    valides = sum(est_valide(note) for note in notes_finales)
    return 100 * valides / len(notes_finales)


def resume_notes(notes_finales: pd.Series) -> dict[str, float]:
    """Calcule les statistiques descriptives d'une série de notes.

    Les valeurs vides (``NaN``) sont ignorées. La moyenne, la médiane et
    l'écart-type sont calculés avec NumPy ; l'écart-type est l'écart-type
    d'échantillon (``ddof=1``).

    Args:
        notes_finales: Série (ou séquence) de notes finales, éventuellement
            avec des valeurs manquantes.

    Returns:
        Un dictionnaire avec ``moyenne``, ``mediane`` et ``ecart_type``.
        ``ecart_type`` vaut ``NaN`` s'il reste moins de deux valeurs.

    Raises:
        ValueError: Si la série ne contient aucune valeur numérique après
            suppression des valeurs vides.

    Examples:
        >>> resume_notes(pd.Series([8.0, 12.0, 16.0]))
        {'moyenne': 12.0, 'mediane': 12.0, 'ecart_type': 4.0}
    """
    valeurs = pd.Series(notes_finales, dtype="float64").dropna().to_numpy()
    if valeurs.size == 0:
        raise ValueError(
            "La série des notes finales est vide : "
            "les statistiques ne peuvent pas être calculées."
        )
    ecart_type = float(np.std(valeurs, ddof=1)) if valeurs.size > 1 else float("nan")
    return {
        "moyenne": float(np.mean(valeurs)),
        "mediane": float(np.median(valeurs)),
        "ecart_type": ecart_type,
    }


def notes_evaluees(notes: pd.DataFrame) -> pd.DataFrame:
    """Retourne les lignes de notes dont la note finale est renseignée.

    Les lignes dont ``note_finale`` est vide (étudiants absents) sont
    écartées.

    Args:
        notes: Table des notes contenant la colonne ``note_finale``.

    Returns:
        Une copie de la table limitée aux notes évaluées.
    """
    # dropna enlève les lignes dont la note finale est vide (les absents)
    return notes.dropna(subset=["note_finale"])


def resume_global(
    notes: pd.DataFrame, etudiants: pd.DataFrame, cours: pd.DataFrame
) -> dict[str, int | float]:
    """Calcule les indicateurs globaux du bulletin.

    Args:
        notes: Table des notes.
        etudiants: Table des étudiants.
        cours: Table des cours.

    Returns:
        Un dictionnaire contenant ``nb_etudiants``, ``nb_cours``,
        ``nb_notes``, ``nb_evalues``, ``moyenne``, ``mediane``,
        ``ecart_type`` et ``taux_reussite``.

    Raises:
        ValueError: Si aucune note n'est évaluée, les statistiques et le
            taux de réussite ne peuvent pas être calculés.
    """
    evaluees = notes_evaluees(notes)
    statistiques = resume_notes(evaluees["note_finale"])
    return {
        "nb_etudiants": len(etudiants),
        "nb_cours": len(cours),
        "nb_notes": len(notes),
        "nb_evalues": len(evaluees),
        "moyenne": statistiques["moyenne"],
        "mediane": statistiques["mediane"],
        "ecart_type": statistiques["ecart_type"],
        "taux_reussite": taux_reussite(evaluees["note_finale"]),
    }


def resume_cours(notes: pd.DataFrame, cours: pd.DataFrame) -> pd.DataFrame:
    """Calcule les statistiques de chaque cours.

    Args:
        notes: Table des notes.
        cours: Table des cours.

    Returns:
        Un DataFrame avec une ligne par cours et les colonnes
        ``id_cours``, ``code_cours``, ``nom_cours``, ``nb_evalues``,
        ``moyenne``, ``taux_reussite``, ``meilleure`` et ``pire``.
        Les valeurs numériques valent ``NaN`` pour un cours sans note
        évaluée.
    """
    resultats = []
    evaluees = notes_evaluees(notes)
    # itertuples parcourt la table cours ligne par ligne
    for un_cours in cours.itertuples():
        # on garde les notes finales des lignes dont id_cours est celui du cours
        notes_finales = evaluees.loc[evaluees["id_cours"] == un_cours.id_cours, "note_finale"]
        # un cours sans note (OPT201) n'a ni moyenne ni meilleure note : on met nan (« pas un nombre »)
        a_des_notes = len(notes_finales) > 0
        resultats.append({
            "id_cours": un_cours.id_cours,
            "code_cours": un_cours.code_cours,
            "nom_cours": un_cours.nom_cours,
            "nb_evalues": len(notes_finales),
            "moyenne": notes_finales.mean() if a_des_notes else float("nan"),
            "taux_reussite": taux_reussite(notes_finales) if a_des_notes else float("nan"),
            "meilleure": notes_finales.max() if a_des_notes else float("nan"),
            "pire": notes_finales.min() if a_des_notes else float("nan"),
        })
    return pd.DataFrame(resultats)


def resume_etudiants(
    notes: pd.DataFrame, etudiants: pd.DataFrame, cours: pd.DataFrame
) -> pd.DataFrame:
    """Calcule les statistiques de chaque étudiant.

    Args:
        notes: Table des notes.
        etudiants: Table des étudiants.
        cours: Table des cours (conservé pour homogénéité avec les autres
            fonctions de résumé, non utilisé ici).

    Returns:
        Un DataFrame avec une ligne par étudiant et les colonnes
        ``id_etudiant``, ``matricule``, ``nom_complet``, ``cohorte``,
        ``nb_cours``, ``nb_valides`` et ``moyenne``.
    """
    evaluees = notes_evaluees(notes)
    resultats = []
    for un_etudiant in etudiants.itertuples():
        # les lignes de notes de cet étudiant seulement
        siennes = evaluees[evaluees["id_etudiant"] == un_etudiant.id_etudiant]
        resultats.append({
            "id_etudiant": un_etudiant.id_etudiant,
            "matricule": un_etudiant.matricule,
            "nom_complet": f"{un_etudiant.prenom} {un_etudiant.nom}",
            "cohorte": un_etudiant.cohorte,
            "nb_cours": len(siennes),
            "nb_valides": int(sum(est_valide(s) for s in siennes["note_finale"])),
            "moyenne": siennes["note_finale"].mean() if len(siennes) else float("nan"),
        })
    return pd.DataFrame(resultats)


def meilleurs_etudiants(
    notes: pd.DataFrame,
    etudiants: pd.DataFrame,
    cours: pd.DataFrame,
    id_cours: int,
    nombre: int = 3,
) -> pd.DataFrame:
    """Retourne les meilleurs étudiants d'un cours selon leur note finale.

    Les lignes dont la note finale est vide (absents) sont ignorées. Le
    classement est trié de la meilleure note à la moins bonne.

    Args:
        notes: Table des notes.
        etudiants: Table des étudiants.
        cours: Table des cours, utilisée pour vérifier que ``id_cours``
            existe.
        id_cours: Identifiant du cours à classer.
        nombre: Nombre maximum d'étudiants à retourner (entier strictement
            positif). Vaut 3 par défaut.

    Returns:
        Un DataFrame avec les colonnes ``matricule``, ``nom_complet`` et
        ``note_finale``, une ligne par étudiant du meilleur au dernier.
        La table est vide (avec les mêmes colonnes) si le cours n'a aucune
        note évaluée.

    Raises:
        ValueError: Si ``id_cours`` ne correspond à aucun cours, ou si
            ``nombre`` est inférieur ou égal à 0.
        TypeError: Si ``nombre`` n'est pas un entier.
    """
    if isinstance(nombre, bool) or not isinstance(nombre, numbers.Integral):
        raise TypeError(
            "Le nombre d'étudiants à retourner doit être un entier, "
            f"reçu {type(nombre).__name__} : {nombre!r}."
        )
    if nombre <= 0:
        raise ValueError(
            "Le nombre d'étudiants à retourner doit être strictement positif, "
            f"reçu {nombre}."
        )
    nombre = int(nombre)

    if not (cours["id_cours"] == id_cours).any():
        raise ValueError(
            f"Cours inexistant : aucun cours ne correspond à id_cours={id_cours!r}."
        )

    colonnes = ["matricule", "nom_complet", "note_finale"]
    evaluees = notes_evaluees(notes)
    notes_cours = evaluees[evaluees["id_cours"] == id_cours]
    if notes_cours.empty:
        return pd.DataFrame(columns=colonnes)

    classement = notes_cours.merge(
        etudiants[["id_etudiant", "matricule", "prenom", "nom"]],
        on="id_etudiant",
        how="left",
    )
    classement["nom_complet"] = classement["prenom"] + " " + classement["nom"]
    classement = classement.sort_values("note_finale", ascending=False, kind="stable")
    return classement[colonnes].head(nombre).reset_index(drop=True)
