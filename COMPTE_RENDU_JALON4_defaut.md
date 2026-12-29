# Jalon 4 — Section « défaut du code » (compte rendu)

## Ce que faisait le code (avant correction)

La fonction `est_valide` dans `analyse_etudiants/src/analyse_etudiants/analyse.py`
déterminait si une note était validée au regard du seuil de validation
(`SEUIL_VALIDATION = 10.0`) avec un test **strict** :

```python
def est_valide(note):
    return note > SEUIL_VALIDATION
```

Une note finale exactement égale à `10.0` était donc comptée comme un échec,
alors que `10` est le seuil de validation et devrait être inclus (`>=`).

## Le test qui a révélé le défaut

Le test d’intégration `test_taux_reussite_global_egal_a_colonne_statut`
(comme `tests/test_analyse.py`) calcule le taux de réussite avec le code et le
compare à la colonne `statut` de `donnees/notes.csv`.

- Colonne `statut` : **117 « admis »** sur 193 notes évaluées → **60,62 %**
- Taux calculé par le code défectueux : 112 validés sur 193 → **58,03 %**

L’écart de 2,59 points correspond exactement aux 5 notes finales égales à
`10.0` (ALG201 × 2, PY201 × 1, STA201 × 2) que le code comptait à tort comme
des ajournés. Le test affichait `58.03 != 60.62` et échouait : le défaut était
révélé.

## La correction

Cause racine : l’opérateur de comparaison strict `>` au lieu de `>=`.

Correction dans `analyse.py` :

```python
def est_valide(note):
    return note >= SEUIL_VALIDATION
```

Après correction :
- `est_valide(10.0) is True`
- Le taux de réussite global passe à **60,62 %**, identique à la colonne
  `statut` de `notes.csv`.
- Les rapports impactés par rapport à `sorties_avant/` : `rapport_global.txt`,
  `cours/ALG201.txt`, `cours/PY201.txt`, `cours/STA201.txt`, et le
  `nb_valides` des étudiants concernés.

Un test de non-régression (`test_est_valide_10_est_valide_non_regression`)
empêche que ce défaut revienne.

## Réponses aux questions du jalon

**Qu’est-ce qui a révélé le défaut ?**
Un test d’intégration qui compare le taux de réussite calculé par le code à la
colonne `statut` de `notes.csv`. Sans ce test, le défaut restait invisible
puisque les tests unitaires existants passaient avec le code faux.

**Un test vert prouve-t-il que le code est correct ?**
Non. Un test vert prouve seulement que le code passe les scénarios que tu as
imaginés. Il ne couvre pas l’imprévu (cas non prévus, données réelles non
testées, interactions entre fonctions). Ici, les 3 tests fournis passaient
pourtant avec le défaut dedans. Les tests augmentent la confiance ; ils ne
prouvent pas l’absence de bugs.
