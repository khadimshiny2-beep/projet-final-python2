# TODO — Membre B

Répartition du travail du binôme — Projet de Programmation Python 2.
Source : `repartition_taches_binome.pdf` (à rendre avec le compte rendu).
Membres : [Prénom A] [Nom A] (A) et [Prénom B] [Nom B] (B) — **date limite : 9 janvier 2027**.

## Règles communes

- [x] Un seul dépôt GitHub, ≥ 5 commits au total, chacun **sous son propre nom**
- [x] Relecture croisée à chaque jalon : lire le code de l'autre et poser au moins une question avant le commit
- [ ] Savoir expliquer **toutes** les lignes du dépôt (y compris celles de A) à la soutenance
- [ ] Jalons dans l'ordre : pas de jalon suivant tant que le point de contrôle n'est pas vert
- [ ] Interdits : modifier `donnees/`, versionner `.venv/`, `sorties/`, `dist/`, `.pypirc` ou le jeton TestPyPI

## Calendrier

| Période | Jalons | Objectif |
|---|---|---|
| 22 – 26 déc. | 0 et 1 | Dépôt, env. virtuel, décomposition du code |
| 27 – 29 déc. | 2 et 3 | API publique, docstrings, annotations, validation |
| 30 déc. – 1ᵉʳ jan. | 4 | Tests (≥ 8) et défaut du code |
| 2 – 4 jan. | 5 | `resume_notes` et `meilleurs_etudiants` |
| 5 – 6 jan. | 6 | `pyproject.toml`, README |
| 7 jan. | 7 | Build, TestPyPI, environnement vierge |
| 8 jan. | — | Compte rendu PDF + relecture croisée + formulaire |

---

## Jalon 0 — Organisation

- [x] Créer et activer `.venv`
- [ ] `python -m pip install -e .` puis `python -m pip install pandas pytest`
- [ ] Lancer `python -m pytest` : les 3 tests fournis passent
- [ ] Relire le commit initial poussé par A (`.venv/` bien dans `.gitignore`)

**Point de contrôle :** `.venv` ignoré par Git, premier commit présent, pytest vert.

## Jalon 1 — Lire et décomposer le code (OS1)

- [ ] Relire le rapport global d'A et refaire la comparaison avec les valeurs de référence de l'énoncé (deux lectures = moins d'oublis)
- [ ] Créer `formater_rapport_etudiant` (`rapport.py`)
- [ ] Créer `ecrire_texte` avec `os.makedirs(..., exist_ok=True)` et `open`
- [ ] Créer `generer_rapports` (appelle les autres, écrit tout, retourne `{"global": 1, "cours": 7, "etudiants": 40}`)
- [ ] Réduire `executer` à : charger les 3 tables → appeler `generer_rapports` → afficher un message
- [ ] Après **chaque** fonction : relancer et comparer avec `sorties_avant/`
- [ ] Relire les 3 fonctions créées par A (`resume_global`, `formater_rapport_global`, `formater_rapport_cours`)

**Point de contrôle :** `sorties/` strictement identique à `sorties_avant/`, les 6 fonctions existent, `executer` n'est plus un seul bloc.

## Jalon 2 — API publique et package installable (OS2)

- [ ] Vérifier que `from analyse_etudiants import charger_notes, taux_reussite` fonctionne
- [ ] Tester `demo.py` depuis un **autre dossier** contenant un `donnees/`, package installé
- [ ] Répondre : *que se passe-t-il si un utilisateur importe une fonction par son chemin complet alors qu'elle n'est pas dans `__all__` ?*

**Point de contrôle :** import public fonctionnel, `demo.py` tourne hors du projet.

## Jalon 3 — Qualité du code (OS3)

- [ ] **Annotations de types** partout (`pd.DataFrame`, `pd.Series`, …)
- [ ] **Validation des entrées** : `calculer_note_finale` (nombre, 0–20), `taux_reussite` (série non vide)
- [ ] Vérifier : `calculer_note_finale(25)` et `taux_reussite(série vide)` lèvent une exception au message clair
- [ ] Répondre : *pourquoi les annotations de types ne suffisent-elles pas à valider les entrées ?*
- [ ] Relire les docstrings de A (style Google : Args / Returns / Raises)

**Point de contrôle :** exceptions claires ; docstrings, annotations et validation couvrent tout le code public. Relecture croisée : docstrings relues par B, validations relues par A.

## Jalon 4 — Tests et défaut du code (OS4)

- [ ] Créer les tests du cours sans note (**OPT201** → rapport avec `n/a`) et de l'étudiant sans note (**M26140**)
- [ ] Utiliser `tmp_path` pour les fichiers temporaires
- [ ] Exécuter le test d'A qui compare le taux de réussite (60,62 %) à la colonne `statut` de `notes.csv` : il doit échouer
- [ ] **Trouver la cause racine du défaut**, le corriger dans le code fourni, ajouter un test de non-régression
- [ ] Répondre : *qu'est-ce qui a révélé le défaut ? Un test vert prouve-t-il que le code est correct ?*
- [ ] Documenter ensemble (avec A) le défaut : ce qu'il faisait, le test qui l'a révélé, la correction — obligatoire pour le compte rendu et la soutenance

**Point de contrôle :** `python -m pytest` entièrement vert, ≥ 8 tests, taux de réussite global 60,62 %.

## Jalon 5 — Nouvelles fonctions

- [ ] `meilleurs_etudiants(notes, etudiants, cours, id_cours, nombre=3)` : colonnes `matricule`, `nom_complet`, `note_finale`, du meilleur au dernier
- [ ] Ignore les absents ; table vide pour un cours sans note (OPT201)
- [ ] Refuse par une exception adaptée : cours inexistant, `nombre` ≤ 0, `nombre` non entier
- [ ] Tests + docstrings Google + annotations
- [ ] Afficher le résultat dans le rapport de chaque cours, sous les statistiques
- [ ] Relire et exécuter `resume_notes` de A (moyenne, médiane, écart-type `ddof=1` ; vérifier médiane 10,80 et écart-type 3,58 dans le rapport global)

**Point de contrôle :** rapport global affiche médiane 10,80 et écart-type 3,58 ; les deux fonctions sont testées et intégrées.

## Jalon 6 — Métadonnées du package (OS5)

- [ ] Écrire le **README.md** complet : installation, fonctionnalités, exemple d'utilisation, justification de toute bibliothèque hors Pandas/NumPy/Matplotlib
- [ ] Relire le `pyproject.toml` de A (nom `analyse-etudiants-nom1-nom2`, extras, dépendances, `pytest` dans le groupe dev)
- [ ] Après la réinstallation de A : vérifier `python -m pip show` (version + `Requires:`), puis relancer `python -m pytest`

**Point de contrôle :** `pip show` affiche version et dépendances ; pytest reste vert.

## Jalon 7 — Construction, publication, validation (OS6)

- [ ] Créer `validation/` **hors du projet**, avec un environnement neuf
- [ ] Installer le package depuis TestPyPI avec `--no-deps`, puis Pandas/NumPy depuis le vrai PyPI
- [ ] Copier `demo.py` + `donnees/` dans `validation/` et lancer `python demo.py`
- [ ] Vérifier la sortie attendue : `40` / `7` / `196` / `Moyenne générale : 10.87` / `Taux de réussite : 60.62 %`
- [ ] Relire la publication d'A (page TestPyPI accessible, `.pypirc` et jeton hors Git, message de refus à la 2ᵉ ré-essai noté)
- [ ] Répondre : *pourquoi valider dans un environnement vierge et depuis un autre dossier ? Que faire si on découvre une erreur après publication ?*

**Point de contrôle :** page TestPyPI accessible, `demo.py` exécuté hors du projet dans l'environnement vierge.

## Bonus (optionnel, si le temps reste)

- [ ] Entrée de ligne de commande `analyse-etudiants` déclarée dans `pyproject.toml`
  (A s'occupe de la figure Matplotlib dans `sorties/figures/`)

## Compte rendu PDF et soutenance

- [ ] Captures et textes des **jalons 4 à 7** (étapes, questions, capture, courte explication)
- [ ] Réponses aux questions de compréhension des jalons 4 à 7
- [ ] Section **version choisie et justification** + section **répartition du travail** (le PDF)
- [ ] Relecture complète du PDF avant dépôt du formulaire Google
- [ ] Répétition de soutenance le 8 janvier : A présente OS1–OS3, B présente OS4–OS6, puis questions croisées
