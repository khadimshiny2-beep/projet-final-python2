# TODO — Membre B — jalons 1, 3, 5, 7

**Alternance :** je fais les jalons **1, 3, 5, 7** ; A fait les **0, 2, 4, 6** (un jalon chacun, l'autre fait le suivant). Sur les jalons d'A, mon rôle est la relecture.
Répartition du travail — Projet Python 2. Source : `repartition_taches_binome.pdf`.
Membres : [Prénom A] [Nom A] (A) et [Prénom B] [Nom B] (B) — **date limite : 9 janvier 2027**.

## Règles communes

- [x] Un seul dépôt GitHub, ≥ 5 commits au total, chacun **sous son propre nom** (mes commits : jalons 1, 3, 5, 7)
- [x] Relecture croisée à chaque jalon : avant le commit de fin de jalon de l'autre, lire son code et poser au moins une question
- [ ] Savoir expliquer **toutes** les lignes du dépôt (y compris les jalons 0, 2, 4, 6 d'A) à la soutenance
- [x] Jalons dans l'ordre : chaque jalon commence **après** le commit du jalon précédent de l'autre
- [x] Interdits : modifier `donnees/`, versionner `.venv/`, `sorties/`, `dist/`, `.pypirc` ou le jeton TestPyPI

## Calendrier

| Période            | Jalon                   | Qui                 |
| ------------------ | ----------------------- | ------------------- |
| 22 – 26 déc.       | 0 — Organisation        | A                   |
| 22 – 26 déc.       | 1 — Décomposition       | **B (moi)**         |
| 27 – 29 déc.       | 2 — API publique        | A                   |
| 27 – 29 déc.       | 3 — Qualité du code     | **B (moi)**         |
| 30 déc. – 1ᵉʳ jan. | 4 — Tests et défaut     | A                   |
| 2 – 4 jan.         | 5 — Nouvelles fonctions | **B (moi)**         |
| 5 – 6 jan.         | 6 — Métadonnées         | A                   |
| 7 jan.             | 7 — Publication         | **B (moi)**         |
| 8 jan.             | Compte rendu PDF        | A assemble, B relit |

---

## Pré-requis — mon environnement (avant le jalon 1)

Le dépôt vient d'A (jalon 0). Sur **ma machine** — l'énoncé appelle ça jalon 0, c'est du matériel local, pas un jalon du projet :

- [x] Créer et activer `.venv`
- [x] `python -m pip install -e .` puis `python -m pip install pandas pytest`
- [x] `python -m pytest` : les 3 tests fournis passent
- [x] Relire le commit initial d'A (`.venv/` bien dans `.gitignore`)

---

# MES JALONS

## Jalon 1 — Lire et décomposer le code (moi)

⏳ **Après le dépôt d'A (jalon 0) et mon pré-requis ci-dessus.**

- [x] Lancer `python -m analyse_etudiants.principal`, lire `sorties/rapport_global.txt`, comparer aux valeurs de référence et **noter les écarts** → **les transmettre à A** (il en a besoin au jalon 4) — écarts détaillés dans `HANDOFF_jalon1_vers_A.md`
- [x] Copier `sorties/` en `sorties_avant/` **avant toute modification**
- [x] Lire `executer` dans `rapport.py` et repérer les 4 métiers : charger / calculer / formater le texte / écrire les fichiers
- [x] Créer `resume_global` (`analyse.py`) : dictionnaire `nb_etudiants`, `nb_cours`, `nb_notes`, `nb_evalues`, `moyenne`, `taux_reussite`
- [x] Créer `formater_rapport_global` (`rapport.py`)
- [x] Créer `formater_rapport_cours` (`rapport.py`, cas du cours sans note : `n/a`)
- [x] Créer `formater_rapport_etudiant` (`rapport.py`)
- [x] Créer `ecrire_texte` avec `os.makedirs(..., exist_ok=True)` et `open`
- [x] Créer `generer_rapports` : appelle les fonctions ci-dessus, écrit tous les fichiers, retourne `{"global": 1, "cours": 7, "etudiants": 40}`
- [x] Après **chaque** fonction : relancer et comparer avec `sorties_avant/`
- [x] Réduire `executer` à : charger les 3 tables → appeler `generer_rapports` → afficher un message (plus de calcul ni de texte dedans)

**Point de contrôle :** `sorties/` strictement identique à `sorties_avant/`, les 6 fonctions existent, `executer` n'est plus un seul bloc.
**Handoff vers A :** lui transmettre les écarts notés sur le rapport global, puis commit du jalon.

## Jalon 3 — Qualité du code (moi)

⏳ **Après l'API publique d'A (jalon 2).**

- [x] **Docstrings style Google** (Args / Returns / Raises) sur tous les modules et fonctions publics
- [x] **Annotations de types** partout (`pd.DataFrame`, `pd.Series`, …)
- [x] **Validation des entrées** : `calculer_note_finale` (nombre, 0–20), `taux_reussite` (série non vide)
- [x] Messages d'erreur clairs dans le chargement : fichier absent, colonne manquante, sans plantage brutal
- [x] Vérifier : `calculer_note_finale(25)` et `taux_reussite` sur série vide lèvent une exception au message clair
- [x] Répondre : _pour une note de 25, faut-il lever `TypeError` ou `ValueError` ? Et pour la chaîne `"12"` ?_

  - Pour `25` : **`ValueError`** — c'est bien un nombre (bon type), mais sa valeur est hors de l'intervalle autorisé [0, 20].
  - Pour `"12"` : **`TypeError`** — c'est une chaîne de caractères, donc le type attendu (nombre) n'est pas respecté ; on ne convertit pas implicitement pour éviter les surprises.

- [x] Répondre : _pourquoi les annotations de types ne suffisent-elles pas à valider les entrées ?_

  - Les annotations sont des indications pour les humains et les outils d'analyse statique (IDE, mypy, pyright) : **Python ne les vérifie pas à l'exécution**. Rien n'empêche d'appeler `calculer_note_finale(25, 10)` ou `calculer_note_finale("12", 10)` : sans contrôles explicites, le code calculerait une note fausse (25) ou planterait avec une erreur interne peu claire. Les annotations documentent le contrat ; les contrôles (`isinstance`, comparaisons) le font respecter.

**Point de contrôle :** les deux exceptions lèvent un message clair ; docstrings, annotations et validation couvrent tout le code public.

## Jalon 5 — Nouvelles fonctions (moi)

⏳ **Après les tests verts d'A (jalon 4).**

- [x] `resume_notes(notes_finales)` dans `analyse.py` avec **NumPy** : moyenne, médiane, écart-type échantillon (`ddof=1`)
- [x] Ignore les valeurs vides, refuse une série vide
- [x] Tests avec des valeurs calculées **à la main** ; docstrings + annotations — `tests/test_jalon5.py`
- [x] Afficher les statistiques dans le rapport global : médiane **10,80**, écart-type **3,58**
- [x] `meilleurs_etudiants(notes, etudiants, cours, id_cours, nombre=3)` : colonnes `matricule`, `nom_complet`, `note_finale`, du meilleur au dernier
- [x] Ignore les absents ; table vide pour un cours sans note (OPT201)
- [x] Refuse par une exception adaptée : cours inexistant (`ValueError`), `nombre` ≤ 0 (`ValueError`) ou non entier (`TypeError`)
- [x] Tests + docstrings + affichage du résultat dans le rapport de chaque cours, sous les statistiques

**Point de contrôle :** rapport global affiche médiane **10.80** et écart-type **3.58** ; les deux fonctions sont testées et intégrées (les 2 nouvelles fonctions sont aussi ajoutées à `__init__.py` / `__all__`). Vérifié : `python -m pytest` → 57 tests passent.

## Jalon 7 — Construction, publication, validation (moi)

⏳ **Après le `pyproject.toml` d'A (jalon 6).**

- [x] `python -m pytest` vert → supprimer `dist/` → `python -m build` → `python -m twine check dist/*` — 57 tests verts, roue + sdist construits, `twine check` : PASSED (après ajout de `numpy>=1.26` dans `pyproject.toml`)
- [x] Créer un compte TestPyPI et un jeton, publier avec `python -m twine upload --repository testpypi dist/*` — publié en `0.1.0` : https://test.pypi.org/project/analyseur-de-notes-khadim-gueye-mame-binta-niang/0.1.0/
- [x] **Relancer la même commande d'envoi et noter le message de refus** — `HTTPError: 400 Bad Request` ; message complet : `400 File already exists ('analyseur_de_notes_khadim_gueye_mame_binta_niang-0.1.0-py3-none-any.whl', with blake2_256 hash '...')`. Une première relance de l'archive identique avait reçu `200 OK` sans créer de nouvelle version ; après reconstruction (même contenu, horodatage différent), TestPyPI refuse bien le doublon.
- [x] S'assurer que `.pypirc` et le jeton restent hors du projet et hors Git — `.pypirc` est dans `C:\Users\7maksacod\.pypirc` (hors dépôt), lu par twine sans être copié dans le projet ni commité ; `.pypirc` est dans `.gitignore`
- [x] Créer `validation/` **hors du projet**, avec un environnement neuf — `C:\Users\7maksacod\validation_analyse_etudiants` avec un `.venv` Python 3.14.6 neuf
- [x] Installer le package depuis TestPyPI **avec `--no-deps`**, puis Pandas/NumPy depuis le vrai PyPI — `analyseur-de-notes-khadim-gueye-mame-binta-niang 0.1.0` depuis TestPyPI, `pandas 3.1.2` et `numpy 2.6.0` depuis PyPI
- [x] Copier `demo.py` + `donnees/` dans `validation/` et lancer `python demo.py` — module importé depuis `validation_analyse_etudiants\.venv\Lib\site-packages`, pas depuis le projet
- [x] Vérifier la sortie attendue : `40` / `7` / `196` / `Moyenne générale : 10.87` / `Taux de réussite : 60.62 %` — sortie exacte obtenue
- [x] Répondre : _pourquoi valider dans un environnement vierge et depuis un autre dossier ? Que faire si on découvre une erreur après publication ?_

  - **Environnement vierge et autre dossier :** cela vérifie que le package est autonome (toutes ses dépendances sont déclarées, rien ne dépend de fichiers locaux du dépôt) et que l'installation depuis TestPyPI fonctionne pour un utilisateur extérieur. C'est aussi pour cela que l'installation se fait avec `--no-deps` puis les dépendances depuis PyPI : on prouve que le package ne dépend pas de l'environnement de développement.
  - **Erreur après publication :** on ne supprime pas une version publiée (cela casserait les installations existantes) ; on corrige le code, on incrémente la version (patch ou plus selon la gravité) et on republie. Le détail des preuves est dans `COMPTE_RENDU_JALON7_publication.md`.

**Point de contrôle :** page TestPyPI accessible, `demo.py` exécuté dans l'environnement vierge sans utiliser le dossier du projet.

---

# JALONS D'A (0, 2, 4, 6) — mon rôle : relecture

Règle : avant le commit de fin de jalon d'A, je lis son code et je pose au moins une question.

- [x] **Jalon 2** : relire `__init__.py` / `__all__` — rien d'utile n'est oublié, rien d'interne n'est exposé — relecture et questions dans `RETOUR_jalon2_vers_A.md`
- [x] **Jalon 4** : relire les tests et la correction du défaut ; je dois pouvoir expliquer le défaut moi-même à la soutenance — relecture et question dans `RETOUR_jalon4_vers_A.md`
- [x] **Jalon 6** : relire `pyproject.toml` et `README.md` (nom, version justifiée, extras, dépendances, pytest en dev) — relecture, points à corriger et questions dans `RETOUR_jalon6_vers_A.md` ; B a corrigé `numpy>=1.26`, les exemples et l'API dans les READMEs avant publication
- [ ] Être prêt à expliquer les jalons 0, 2, 4, 6 à la soutenance

---

## Compte rendu PDF et soutenance (B)

- [ ] Captures et textes des **jalons 1, 3, 5, 7** (étapes, questions, capture, courte explication)
- [ ] Réponses aux questions de compréhension des jalons 1, 3, 5, 7
- [ ] Section **répartition du travail** (le PDF)
- [ ] Relecture complète du PDF avant dépôt du formulaire Google
- [ ] Répétition le 8 janvier : je présente les jalons 1, 3, 5, 7, A présente 0, 2, 4, 6, puis questions croisées

## Bonus (optionnel, si le temps reste)

- [ ] Entrée de ligne de commande `analyse-etudiants` déclarée dans `pyproject.toml`
      ⏳ **après le `pyproject.toml` d'A (jalon 6)** — se coordonner avec lui
      (A fait la figure Matplotlib dans `sorties/figures/`)
