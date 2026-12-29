# analyseur-de-notes

Package d'analyse de notes d'étudiants : chargement des CSV, calcul des notes finales et taux de réussite, génération de rapports texte par étudiant, par cours et global.

## Installation

Depuis la racine du projet (`analyse_etudiants/`) :

```bash
pip install -e .
```

Pour lancer les tests (groupe de développement) :

```bash
pip install -e ".[dev]"
python -m pytest
```

## Fonctionnalités

- `charger_notes`, `charger_etudiants`, `charger_cours` : lecture des CSV avec validation des colonnes et gestion des absents (`note_finale` vide).
- `calculer_note_finale(cc, examen)` : 40 % contrôle continu + 60 % examen, arrondi à 2 décimales.
- `est_valide(note)` : note >= 10.0 (seuil de validation inclus).
- `taux_reussite(notes_finales)` : pourcentage de notes validées.
- `resume_global`, `resume_cours`, `resume_etudiants` : indicateurs globaux et par entité.
- `resume_notes(notes_finales)` : moyenne, médiane, écart-type échantillon (NumPy).
- `meilleurs_etudiants(notes, etudiants, cours, id_cours, nombre=3)` : top N d'un cours.
- `generer_rapports` : écrit les rapports texte (`rapport_global.txt`, `cours/*.txt`, `etudiants/*.txt`).

## Exemple d'utilisation

```python
from analyse_etudiants import charger_notes, taux_reussite, est_valide

notes = charger_notes("donnees")
print(taux_reussite(notes["note_finale"]))   # 60.62 %
print(est_valide(10.0))                      # True (seuil inclus)
```

## Dépendances

- `pandas>=2.2` (runtime) — manipulation des tableaux de notes (DataFrame/Series).
- `pytest>=8.0` (développement, groupe `dev`) — tests unitaires et d'intégration.

Aucune bibliothèque hors Pandas/NumPy n'est requise à l'exécution. NumPy est utilisé par `resume_notes` (jalon 5, membre B) pour la médiane et l'écart-type ; il est déjà installé comme dépendance transitive de pandas.

## Questions du jalon 6

**Quelle différence entre nom de distribution et nom d'import ?**
Le nom de distribution (`analyseur-de-notes-khadim-gueye-mame-binta-niang`) est celui sous lequel le package est publié sur PyPI/TestPyPI et installé par `pip`. Le nom d'import (`analyse_etudiants`) est celui utilisé dans le code Python (`from analyse_etudiants import ...`). Ils peuvent différer : la distribution utilise des tirets et est normalisée (minuscules), tandis que le module d'import suit les conventions Python (sous-lignés).

**Pourquoi `pandas>=2.2` plutôt que `pandas` seul ?**
`pandas>=2.2` exprime une version minimale : on garantit que le code fonctionne avec pandas 2.2 ou plus récent, tout en acceptant les futures versions compatibles. Cela évite de bloquer inutilement les utilisateurs sur une version exacte, tout en protégeant contre une version trop ancienne qui manquerait des fonctionnalités utilisées.

Python >= 3.10 requis.
