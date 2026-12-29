# analyseur-de-notes

Package d'analyse de notes d'étudiants : chargement des CSV, calcul des notes finales et taux de réussite, génération de rapports texte.

## Installation

```bash
pip install -e .
```

Pour lancer les tests :

```bash
pip install -e ".[dev]"
python -m pytest
```

## Utilisation

```python
from analyse_etudiants import charger_notes, taux_reussite, est_valide

notes = charger_notes("donnees")
print(taux_reussite(notes["note_finale"]))
```

## Dépendances

- `pandas>=2.2` (runtime)
- `pytest>=8.0` (développement, groupe `dev`)

Python >= 3.10.
