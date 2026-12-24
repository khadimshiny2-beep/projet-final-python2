# TODO — Membre A

Répartition du travail du binôme — Projet de Programmation Python 2.
Source : `repartition_taches_binome.pdf` (à rendre avec le compte rendu).
Membres : [Prénom A] [Nom A] (A) et [Prénom B] [Nom B] (B) — **date limite : 9 janvier 2027**.

## Règles communes

- [ ] Un seul dépôt GitHub, ≥ 5 commits au total, chacun **sous son propre nom**
- [ ] Relecture croisée à chaque jalon : lire le code de l'autre et poser au moins une question avant le commit
- [ ] Savoir expliquer **toutes** les lignes du dépôt (y compris celles de B) à la soutenance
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

- [ ] Créer le dépôt GitHub avec le contenu du dossier fourni
- [ ] Ajouter le collègue comme collaborateur
- [ ] Premier commit (message clair)
- [ ] Relire la mise en place de l'environnement et le résultat de pytest par B

**Point de contrôle :** `.venv` ignoré par Git, premier commit présent, pytest vert.

## Jalon 1 — Lire et décomposer le code (OS1)

- [ ] Lancer `python -m analyse_etudiants.principal`, lire `sorties/rapport_global.txt`, comparer aux valeurs de référence et **noter les écarts** (à reprendre au jalon 4)
- [ ] Copier `sorties/` en `sorties_avant/` **avant toute modification**
- [ ] Lire `executer` dans `rapport.py` et repérer les 4 métiers : charger / calculer / formater le texte / écrire les fichiers
- [ ] Créer `resume_global` (`analyse.py`) : dictionnaire `nb_etudiants`, `nb_cours`, `nb_notes`, `nb_evalues`, `moyenne`, `taux_reussite`
- [ ] Créer `formater_rapport_global` (`rapport.py`)
- [ ] Créer `formater_rapport_cours` (`rapport.py`, cas du cours sans note : `n/a`)
- [ ] Après **chaque** fonction : relancer et comparer avec `sorties_avant/`
- [ ] Relire les 3 fonctions créées par B (`formater_rapport_etudiant`, `ecrire_texte`, `generer_rapports`)

**Point de contrôle :** `sorties/` strictement identique à `sorties_avant/`, les 6 fonctions existent, `executer` n'est plus un seul bloc.

## Jalon 2 — API publique et package installable (OS2)

- [ ] Décider de l'API publique : ce qu'on expose dans `__init__.py` + `__all__` (et ce qu'on n'expose pas, avec la raison)
- [ ] Importer et déclarer l'API dans `__all__`
- [ ] Répondre : *pourquoi ne pas tout exposer dans `__all__` ?*
- [ ] Relire le test de `demo.py` hors dossier fait par B

**Point de contrôle :** `from analyse_etudiants import charger_notes, taux_reussite` fonctionne, `demo.py` tourne hors du projet.

## Jalon 3 — Qualité du code (OS3)

- [ ] **Docstrings style Google** (Args / Returns / Raises) sur tous les modules et fonctions publics
- [ ] Messages d'erreur clairs dans le chargement : fichier absent, colonne manquante, sans plantage brutal
- [ ] Répondre : *pour une note de 25, faut-il lever `TypeError` ou `ValueError` ? Et pour la chaîne `"12"` ?*
- [ ] Relire et tester les annotations + validations de B (`calculer_note_finale(25)`, `taux_reussite` sur série vide)

**Point de contrôle :** les deux exceptions lèvent un message clair ; docstrings, annotations et validation couvrent tout le code public. Relecture croisée : docstrings relues par B, validations relues par A.

## Jalon 4 — Tests et défaut du code (OS4)

- [ ] Créer `tests/test_analyse.py`
- [ ] Tests de `calculer_note_finale`, `est_valide`, `taux_reussite` : cas normaux, cas limites (0, 20, **note finale exactement 10**), erreurs avec `pytest.raises`
- [ ] Regrouper les cas avec `@pytest.mark.parametrize`
- [ ] **Écrire le test qui compare le taux de réussite calculé (60,62 %) à la colonne `statut` de `notes.csv`** — c'est lui qui doit faire échouer la suite et révéler le défaut
- [ ] Relire la correction et le test de non-régression de B
- [ ] Documenter ensemble (avec B) le défaut : ce qu'il faisait, le test qui l'a révélé, la correction — obligatoire pour le compte rendu et la soutenance

**Point de contrôle :** `python -m pytest` entièrement vert, ≥ 8 tests, taux de réussite global 60,62 %.

## Jalon 5 — Nouvelles fonctions

- [ ] `resume_notes(notes_finales)` dans `analyse.py` avec **NumPy** : moyenne, médiane, écart-type échantillon (`ddof=1`)
- [ ] Ignore les valeurs vides, refuse une série vide
- [ ] Tests avec des valeurs calculées **à la main**, docstrings + annotations
- [ ] Afficher les statistiques dans le rapport global (vérifier médiane **10,80** et écart-type **3,58**)
- [ ] Relire et exécuter `meilleurs_etudiants` de B dans le rapport de chaque cours

**Point de contrôle :** rapport global affiche médiane 10,80 et écart-type 3,58 ; les deux fonctions sont testées et intégrées.

## Jalon 6 — Métadonnées du package (OS5)

- [ ] `pyproject.toml` complet : nom unique `analyse-etudiants-nom1-nom2` (noms sans accents, en minuscules), version choisie **et justifiée**, description, Python ≥ 3.10, dépendances réellement importées, `pytest` dans le groupe de développement (pas dans les dépendances)
- [ ] Réinstaller avec le groupe de développement (`pip install -e ".[dev]"`)
- [ ] Répondre : *quelle différence entre nom de distribution et nom d'import ? Pourquoi `pandas>=2.2` plutôt que `pandas` seul ?*
- [ ] Relire le README écrit par B

**Point de contrôle :** `pip show` affiche version et dépendances ; pytest reste vert.

## Jalon 7 — Construction, publication, validation (OS6)

- [ ] `python -m pytest` vert → supprimer `dist/` → `python -m build` → `python -m twine check dist/*`
- [ ] Créer un compte TestPyPI et un jeton, publier avec `python -m twine upload --repository testpypi dist/*.`
- [ ] **Relancer la même commande d'envoi et noter le message de refus**
- [ ] S'assurer que `.pypirc` reste hors du projet et hors Git, jeton jamais dans le dépôt
- [ ] Relire le résultat de la validation en environnement vierge par B

**Point de contrôle :** page TestPyPI accessible, `demo.py` exécuté hors du projet dans l'environnement vierge.

## Bonus (optionnel, si le temps reste)

- [ ] Figure Matplotlib des moyennes par cours dans `sorties/figures/`, Matplotlib déclaré comme dépendance **facultative** (extra)
  (B s'occupe de l'entrée de ligne de commande `analyse-etudiants`)

## Compte rendu PDF et soutenance

- [ ] Captures et textes des **jalons 0 à 3** (étapes, questions, capture, courte explication)
- [ ] Réponses aux questions de compréhension des jalons 0 à 3
- [ ] Section **défaut du code** (écrite avec B)
- [ ] Assemblage final du PDF et dépôt du formulaire Google
- [ ] Répétition de soutenance le 8 janvier : A présente OS1–OS3, B présente OS4–OS6, puis questions croisées
