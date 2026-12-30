# Compte rendu — Jalon 7 (Membre B) : construction, publication, validation

De : **mame9-hue** (Membre B)
Date : 30 décembre 2026.
Package : `analyseur-de-notes-khadim-gueye-mame-binta-niang` version `0.1.0`.

## 1. Vérifications avant publication

- `python -m pytest -q` : **57 passed**.
- `pyproject.toml` : dépendances d'exécution `pandas>=2.2` et `numpy>=1.26` (ajout de NumPy rendu nécessaire par `resume_notes`), `pytest>=8.0` dans l'extra `dev`.
- `python -m build` après suppression de `dist/` : roue et archive source construites.
- `python -m twine check dist/*` : **PASSED** pour les deux fichiers.
- Métadonnées de la roue vérifiées : `Name`, `Version`, `Requires-Python >=3.10`, `Requires-Dist: pandas>=2.2`, `Requires-Dist: numpy>=1.26`, extra `dev` avec `pytest>=8.0`.

## 2. Publication sur TestPyPI

Commande utilisée (le jeton est lu depuis `C:\Users\7maksacod\.pypirc`, hors dépôt) :

```powershell
python -m twine upload --repository testpypi --non-interactive dist/*
```

Résultat : `Uploading distributions to https://test.pypi.org/legacy/`, envoi de la roue et de l'archive source, code de sortie `0`.

Page publique :
https://test.pypi.org/project/analyseur-de-notes-khadim-gueye-mame-binta-niang/0.1.0/

L'API JSON de TestPyPI confirme la version `0.1.0` et les deux fichiers (`upload_time` 2026-12-30T20:02:15 pour la roue et 2026-12-30T20:02:16 pour la source).

## 3. Relance de la commande d'envoi et refus

- Relance de la **même commande** sur l'archive identique : TestPyPI a répondu `200 OK` sans créer de nouvelle version (horodatage inchangé), donc pas de message de refus dans ce cas précis.
- Après reconstruction des archives (même contenu, horodatage différent dans le zip) et relance de la même commande : refus `HTTPError: 400 Bad Request`, code de sortie `1`.
- Avec `--verbose`, le corps de la réponse est :
  `400 File already exists ('analyseur_de_notes_khadim_gueye_mame_binta_niang-0.1.0-py3-none-any.whl', with blake2_256 hash '...')`.
  TestPyPI refuse donc bien d'écraser un fichier déjà publié.

## 4. Sécurité du jeton

- `.pypirc` se trouve dans le profil utilisateur (`C:\Users\7maksacod\.pypirc`), **hors du dépôt**.
- Aucun `.pypirc` n'a été trouvé dans le projet ; le fichier est ignoré par `.gitignore`.
- Le jeton n'est pas écrit dans les fichiers du dépôt ni dans l'historique Git ; twine lit la configuration et masque le mot de passe dans ses journaux.

## 5. Validation en environnement vierge (hors projet)

Dossier : `C:\Users\7maksacod\validation_analyse_etudiants` (hors de `projet-final-python2`), avec un `.venv` neuf en Python 3.14.6.

```powershell
# Package depuis TestPyPI, sans dépendances
python -m pip install --no-cache-dir --no-deps --index-url https://test.pypi.org/simple/ "analyseur-de-notes-khadim-gueye-mame-binta-niang==0.1.0"

# Dépendances depuis le vrai PyPI
python -m pip install pandas numpy
```

Versions installées : `analyseur-de-notes-khadim-gueye-mame-binta-niang 0.1.0`, `pandas 3.1.2`, `numpy 2.6.0`.

Copie de `demo.py` et du dossier `donnees/` dans `validation_analyse_etudiants/`, puis :

```powershell
python demo.py
```

Sortie obtenue :

```text
Étudiants : 40
Cours : 7
Notes : 196
Moyenne générale : 10.87
Taux de réussite : 60.62 %
```

Contrôles complémentaires :

- `analyse_etudiants.__file__` pointe vers `validation_analyse_etudiants\.venv\Lib\site-packages\analyse_etudiants\__init__.py` ;
- aucun chemin du dossier `projet-final-python2` n'est présent dans `sys.path` ;
- `pip show` indique `Requires: numpy, pandas` et la localisation dans le `.venv` de validation.

## 6. Réponses aux questions de compréhension (Jalon 7)

**Pourquoi valider dans un environnement vierge et depuis un autre dossier ?**
Pour vérifier que le package est réellement autonome : toutes ses dépendances sont déclarées, rien ne repose sur des fichiers locaux du dépôt, et l'installation depuis TestPyPI fonctionne pour un utilisateur extérieur. Un dossier séparé avec un environnement neuf prouve que le package ne dépend pas du contexte de développement.

**Que faire si on découvre une erreur après publication ?**
On ne supprime pas une version déjà publiée, car cela casserait les installations existantes. On corrige le code, on incrémente la version (patch, mineure ou majeure selon la gravité) et on publie cette nouvelle version.
