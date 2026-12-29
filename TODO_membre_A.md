# TODO — Membre A — jalons 0, 2, 4, 6

**Alternance :** je fais les jalons **0, 2, 4, 6** ; B fait les **1, 3, 5, 7** (un jalon chacun, l'autre fait le suivant). Sur les jalons de B, mon rôle est la relecture.
Répartition du travail — Projet Python 2. Source : `repartition_taches_binome.pdf`.
Membres : [Prénom A] [Nom A] (A) et [Prénom B] [Nom B] (B) — **date limite : 9 janvier 2027**.

## Règles communes

- [ ] Un seul dépôt GitHub, ≥ 5 commits au total, chacun **sous son propre nom** (mes commits : jalons 0, 2, 4, 6)
- [ ] Relecture croisée à chaque jalon : avant le commit de fin de jalon de l'autre, lire son code et poser au moins une question
- [ ] Savoir expliquer **toutes** les lignes du dépôt (y compris les jalons 1, 3, 5, 7 de B) à la soutenance
- [ ] Jalons dans l'ordre : chaque jalon commence **après** le commit du jalon précédent de l'autre
- [ ] Interdits : modifier `donnees/`, versionner `.venv/`, `sorties/`, `dist/`, `.pypirc` ou le jeton TestPyPI

## Calendrier

| Période               | Jalon                    | Qui                 |
| ---------------------- | ------------------------ | ------------------- |
| 22 – 26 déc.         | 0 — Organisation        | **A (moi)**   |
| 22 – 26 déc.         | 1 — Décomposition      | B                   |
| 27 – 29 déc.         | 2 — API publique        | **A (moi)**   |
| 27 – 29 déc.         | 3 — Qualité du code    | B                   |
| 30 déc. – 1ᵉʳ jan. | 4 — Tests et défaut    | **A (moi)**   |
| 2 – 4 jan.            | 5 — Nouvelles fonctions | B                   |
| 5 – 6 jan.            | 6 — Métadonnées       | **A (moi)**   |
| 7 jan.                 | 7 — Publication         | B                   |
| 8 jan.                 | Compte rendu PDF         | A assemble, B relit |

---

# MES JALONS

## Jalon 0 — Organisation (moi)

⏳ **Aucune dépendance : c'est le point de départ.**

- [X] Créer le dépôt GitHub avec le contenu du dossier fourni
- [X] Ajouter B comme collaborateur
- [X] Premier commit (message clair)
- [X] Créer et activer `.venv` sur ma machine
- [X] `python -m pip install -e .` puis `python -m pip install pandas pytest`
- [X] Vérifier que `.venv/` est bien dans `.gitignore`
- [X] `python -m pytest` : les 3 tests fournis passent

**Point de contrôle :** `.venv` ignoré par Git, premier commit présent, pytest vert.
**Handoff vers B :** B clone le dépôt et crée son propre environnement (pré-requis dans son fichier) puis démarre le jalon 1.

## Jalon 2 — API publique et package installable (moi)

⏳ **Après le jalon 1 de B** (les 6 fonctions extraites doivent exister pour décider de l'API).

- [X] Décider de l'API publique : ce qu'on expose dans `__init__.py` + `__all__`, et ce qu'on n'expose pas (avec la raison)
- [X] Importer et déclarer l'API dans `__all__`
- [X] Vérifier que `from analyse_etudiants import charger_notes, taux_reussite` fonctionne
- [X] Tester `demo.py` depuis un **autre dossier** contenant un `donnees/`, avec le package installé
- [X] Répondre : *pourquoi ne pas tout exposer dans `__all__` ?*

- Parce que **all** est un contrat : tout ce qui y figure doit continuer de fonctionner dans les prochaines versions, sans exception. L'exposer entièrement reviendrait à figer les détails internes — si on change la mise en forme d'un rapport (formater_rapport_*), ce serait une rupture pour tous les utilisateurs. Une petite API dit clairement ce que le package fait (charger → calculer → rapports) au lieu de montrer comment il est construit.

- [X] Répondre : *que se passe-t-il si un utilisateur importe une fonction par son chemin complet alors qu'elle n'est pas dans l'API publique ?*

- Ça marche quand même — Python n'impose aucune barrière. from analyse_etudiants.rapport import ecrire_texte fonctionne, et **all** ne contrôle que from analyse_etudiants import * et ce que help() affiche. Mais l'utilisateur est alors hors contrat : cette fonction peut être renommée ou supprimée sans prévenir (pas de version majeure nécessaire), sans que ce soit une « rupture » puisqu'elle n'était pas publique. L'API publique est une promesse documentée, pas un mur technique.
  **Point de contrôle :** import public fonctionnel, `demo.py` tourne hors du projet.

## Jalon 4 — Tests et défaut du code (moi)

⏳ **Après le jalon 3 de B**, et après les **écarts que B note au jalon 1** (il te les transmet au handoff — ils servent à comprendre le défaut).

- [x] Créer `tests/test_analyse.py`
- [x] Tests de `calculer_note_finale`, `est_valide`, `taux_reussite` : cas normaux, cas limites (0, 20, **note finale exactement 10**), erreurs avec `pytest.raises`
- [x] Regrouper les cas avec `@pytest.mark.parametrize`
- [x] Utiliser `tmp_path` pour les fichiers temporaires
- [x] Tests du cours sans note (**OPT201** → rapport avec `n/a`) et de l'étudiant sans note (**M26140**)
- [x] **Écrire le test qui compare le taux de réussite calculé (60,62 %) à la colonne `statut` de `notes.csv`** — il doit échouer et révéler le défaut
- [x] **Trouver la cause racine du défaut**, le corriger dans le code fourni, ajouter un test de non-régression
- [x] Répondre : *qu'est-ce qui a révélé le défaut ? Un test vert prouve-t-il que le code est correct ?*
- [x] Rédiger la section « défaut du code » du compte rendu : ce qu'il faisait, le test qui l'a révélé, la correction

**Point de contrôle :** `python -m pytest` entièrement vert, ≥ 8 tests, taux de réussite global 60,62 %.

## Jalon 6 — Métadonnées du package (moi)

⏳ **Après le jalon 5 de B.**

- [x] `pyproject.toml` complet : nom unique `analyseur-de-notes-khadim-gueye-mame-binta-niang` (noms sans accents, en minuscules), version choisie **et justifiée** (0.1.0, dev initial), description, Python ≥ 3.10, dépendances réellement importées (pandas>=2.2), `pytest` dans le groupe de développement
- [x] Réinstaller avec le groupe de développement (`pip install -e ".[dev]"`) et vérifier `python -m pip show`
- [x] Relancer `python -m pytest` après la réinstallation (57 tests verts)
- [x] Écrire le `README.md` complet : installation, fonctionnalités, exemple d'utilisation, justification de toute bibliothèque hors Pandas/NumPy/Matplotlib
- [x] Répondre : *quelle différence entre nom de distribution et nom d'import ? Pourquoi `pandas>=2.2` plutôt que `pandas` seul ?*

**Point de contrôle :** `pip show` affiche version et dépendances (`Requires:`), pytest reste vert.

---

# JALONS DE B (1, 3, 5, 7) — mon rôle : relecture

Règle : avant le commit de fin de jalon de B, je lis son code et je pose au moins une question.

- [ ] **Jalon 1** : relire les 6 fonctions extraites, vérifier que `sorties/` est strictement identique à `sorties_avant/`, et **récupérer les écarts notés** (dont j'ai besoin pour le jalon 4)
- [ ] **Jalon 3** : relire docstrings, annotations et validation ; vérifier les messages d'erreur
- [ ] **Jalon 5** : exécuter et relire `resume_notes` et `meilleurs_etudiants` (valeurs 10,80 / 3,58 dans le rapport global)
- [ ] **Jalon 7** : vérifier la page TestPyPI et le résultat de la validation en environnement vierge
- [ ] Être prêt à expliquer les jalons 1, 3, 5, 7 à la soutenance

---

## Compte rendu PDF et soutenance (A)

- [ ] Captures et textes des **jalons 0, 2, 4, 6** (étapes, questions, capture, courte explication)
- [ ] Réponses aux questions de compréhension des jalons 0, 2, 4, 6
- [ ] Section **version choisie et justification** (jalon 6) — la section « défaut » est dans le jalon 4 ci-dessus
- [ ] Assemblage final du PDF (avec les sections de B) et dépôt du formulaire Google
- [ ] Répétition le 8 janvier : je présente les jalons 0, 2, 4, 6, B présente 1, 3, 5, 7, puis questions croisées

## Bonus (optionnel, si le temps reste)

- [ ] Figure Matplotlib des moyennes par cours → `sorties/figures/`, Matplotlib en dépendance **facultative** (extra)
  (B fait l'entrée de ligne de commande `analyse-etudiants`)
