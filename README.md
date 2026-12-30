# analyse_etudiants

Projet de Programmation Python II — Semestre 2 — LDIA.

Analyse de notes d'étudiants : chargement des fichiers CSV (`donnees/`), calcul des notes finales
(40 % contrôle continu + 60 % examen), taux de réussite, résumés par étudiant, par cours et
génération de rapports texte dans `sorties/`.

**Membres du binôme :**
- **A** : Khadim Gueye (jalons 0, 2, 4, 6)
- **B** : Mame Binta Niang (jalons 1, 3, 5, 7)

---

## Installation

Depuis la racine du projet :

```bash
# Créer et activer l'environnement virtuel
python -m venv .venv
source .venv/bin/activate

# Installer le package en mode développement (+ pytest pour les tests)
pip install -e analyse_etudiants/.[dev]
```

Installation depuis TestPyPI (les dépendances `pandas` et `numpy` viennent de PyPI) :

```bash
pip install --no-deps --index-url https://test.pypi.org/simple/ analyseur-de-notes-khadim-gueye-mame-binta-niang==0.1.0
pip install pandas numpy
```

> Le dossier `.venv/` ne doit pas être versionné (présent dans `.gitignore`).
> Les dossiers `sorties/`, `dist/` et le fichier `.pypirc` ne doivent pas non plus être commités.

## Lancer les tests

```bash
python -m pytest
```

> Point de contrôle jalon 4 : 57 tests verts, taux de réussite global **60,62 %**.

## Exemple d'utilisation

```python
from analyse_etudiants import charger_notes, notes_evaluees, taux_reussite, est_valide

notes = charger_notes("donnees")
evaluees = notes_evaluees(notes)
print(taux_reussite(evaluees["note_finale"]))   # 60.62 %
print(est_valide(10.0))                         # True (le seuil 10 est inclus)
```

Ou en ligne de commande depuis le dossier `analyse_etudiants/` :

```bash
python -m analyse_etudiants.principal
```

Les rapports sont écrits dans `analyse_etudiants/sorties/`.

---

## API publique (`__all__`)

Ce qui est exposé via `from analyse_etudiants import *` et `help()` :

**Chargement :** `charger_cours`, `charger_etudiants`, `charger_notes`

**Calculs :** `calculer_note_finale`, `est_valide`, `taux_reussite`, `notes_evaluees`,
`resume_notes`, `meilleurs_etudiants`, `resume_cours`, `resume_etudiants`, `resume_global`

**Rapports :** `executer`, `generer_rapports`

Ce qui n'est **pas** exposé (détails internes, hors contrat) :
`formater_rapport_global`, `formater_rapport_cours`, `formater_rapport_etudiant`,
`ecrire_texte`, `principal`, `_valider_note`, `SEUIL_VALIDATION`.

### Pourquoi ne pas tout exposer dans `__all__` ?

`__all__` est un **contrat** : tout ce qui y figure doit continuer de fonctionner dans les
prochaines versions, sans exception. Exposer l'intégralité du package reviendrait à figer les
détails internes : si on change la mise en forme d'un rapport (`formater_rapport_*`), ce serait
une rupture pour tous les utilisateurs. Une petite API dit clairement ce que le package fait
(charger → calculer → rapports) au lieu de montrer comment il est construit.

### Que se passe-t-il si on importe une fonction hors de l'API publique par son chemin complet ?

Ça marche quand même — Python n'impose aucune barrière. Par exemple
`from analyse_etudiants.rapport import formater_rapport_cours` fonctionne, et `__all__` ne
contrôle que `from analyse_etudiants import *` et ce que `help()` affiche. Mais l'utilisateur est
alors **hors contrat** : cette fonction peut être renommée ou supprimée sans prévenir (pas de
version majeure nécessaire), sans que ce soit une « rupture » puisqu'elle n'était pas publique.
L'API publique est une promesse documentée, pas un mur technique.

---

## Réponses aux questions des jalons

### Jalon 2 — API publique

Voir la section « API publique (`__all__`) » ci-dessus.

### Jalon 3 — Qualité du code (B)

**Pour une note de 25, faut-il lever `TypeError` ou `ValueError` ? Et pour la chaîne `"12"` ?**

- Pour `25` : **`ValueError`** — c'est bien un nombre (bon type), mais sa valeur est hors de
  l'intervalle autorisé `[0, 20]`.
- Pour `"12"` : **`TypeError`** — c'est une chaîne de caractères, donc le type attendu (nombre)
  n'est pas respecté ; on ne convertit pas implicitement pour éviter les surprises.

**Pourquoi les annotations de types ne suffisent-elles pas à valider les entrées ?**

Les annotations sont des indications pour les humains et les outils d'analyse statique (IDE,
mypy, pyright) : **Python ne les vérifie pas à l'exécution**. Rien n'empêche d'appeler
`calculer_note_finale(25, 10)` ou `calculer_note_finale("12", 10)` : sans contrôles explicites,
le code calculerait une note fausse (25) ou planterait avec une erreur interne peu claire. Les
annotations documentent le contrat ; les contrôles (`isinstance`, comparaisons) le font
respecter.

### Jalon 4 — Tests et défaut du code (A)

**Qu'est-ce qui a révélé le défaut ?**

Un test d'intégration qui compare le taux de réussite calculé par le code à la colonne `statut`
de `donnees/notes.csv` : 117 "admis" sur 193 notes évaluées = **60,62 %**, alors que le code
calculait **58,03 %** (112/193). L'écart correspond exactement aux 5 notes finales égales à
`10.0` (ALG201 × 2, PY201 × 1, STA201 × 2) que le code comptait à tort comme des échecs.

**Un test vert prouve-t-il que le code est correct ?**

Non. Un test vert prouve seulement que le code passe les scénarios que tu as imaginés. Il ne
couvre pas l'imprévu (cas non prévus, données réelles non testées, interactions entre fonctions).
Ici, les 3 tests fournis passaient pourtant avec le défaut dedans. Les tests augmentent la
confiance ; ils ne prouvent pas l'absence de bugs.

**Le défaut et sa correction :**

`est_valide` utilisait `note > SEUIL_VALIDATION` (seuil exclu). Une note de 10.0 était donc
comptée comme un échec. Corrigé en `note >= SEUIL_VALIDATION`. Un test de non-régression
(`est_valide(10.0) is True`) empêche le retour de ce défaut.

### Jalon 6 — Métadonnées du package (A)

**Quelle différence entre nom de distribution et nom d'import ?**

Le **nom de distribution** (`analyseur-de-notes-khadim-gueye-mame-binta-niang` sur PyPI/TestPyPI) est celui sous lequel le
package est publié et installé par `pip`. Le **nom d'import** (`analyse_etudiants`) est celui
utilisé dans le code Python (`from analyse_etudiants import ...`). Ils peuvent différer : la
distribution utilise des tirets et est normalisée (minuscules), tandis que le module d'import
suit les conventions Python (sous-lignés).

**Pourquoi `pandas>=2.2` plutôt que `pandas` seul ?**

`pandas>=2.2` exprime une version minimale : on garantit que le code fonctionne avec pandas 2.2
ou plus récent, tout en acceptant les futures versions compatibles. Cela évite de bloquer
inutilement les utilisateurs sur une version exacte, tout en protégeant contre une version trop
ancienne qui manquerait des fonctionnalités utilisées.

**Version choisie :** `0.1.0`. Justification : première version publique ; l'API publique est
encore instable (pas de garantie de rétro-compatibilité), d'où le `0.x` de SemVer (développement
initial, tout peut changer).

### Jalon 7 — Publication (B)

**Publication :** version `0.1.0` publiée sur TestPyPI :
https://test.pypi.org/project/analyseur-de-notes-khadim-gueye-mame-binta-niang/0.1.0/

**Validation dans un environnement vierge :** dossier séparé
`C:\Users\7maksacod\validation_analyse_etudiants` (hors du dépôt), package installé depuis
TestPyPI avec `--no-deps`, puis `pandas` et `numpy` depuis PyPI. `python demo.py` affiche :

```text
Étudiants : 40
Cours : 7
Notes : 196
Moyenne générale : 10.87
Taux de réussite : 60.62 %
```

**Pourquoi valider dans un environnement vierge et depuis un autre dossier ?**

Pour s'assurer que le package est vraiment autonome : toutes ses dépendances sont déclarées,
rien ne repose sur des fichiers locaux du dépôt, et l'installation depuis TestPyPI fonctionne
pour un utilisateur extérieur. Valider depuis un autre dossier prouve que le package ne dépend
pas du contexte de développement.

**Que faire si on découvre une erreur après publication ?**

On ne supprime pas une version déjà publiée (ça casserait les installations existantes). On
corrige le code, on incrémente la version (patch ou plus selon la gravité), et on republie.

---

## Répartition du travail (jalons)

| Jalon | Thème | Qui |
|-------|-------|-----|
| 0 | Organisation | A |
| 1 | Décomposition du code | B |
| 2 | API publique et package installable | A |
| 3 | Qualité du code | B |
| 4 | Tests et défaut du code | A |
| 5 | Nouvelles fonctions | B |
| 6 | Métadonnées du package | A |
| 7 | Publication | B |

Règle : relecture croisée à chaque jalon avant le commit de fin de jalon de l'autre.

---

## Dépendances

- `pandas>=2.2` (runtime) — manipulation des tableaux de notes.
- `numpy>=1.26` (runtime) — calculs de la moyenne, de la médiane et de l'écart-type dans
  `resume_notes` (jalon 5, membre B).
- `pytest>=8.0` (développement, groupe `dev`) — tests.

Les seules dépendances d'exécution sont Pandas et NumPy.
