# TD13 - Réponses

## Livrables
- `.github/workflows/ci.yml` : job `lint` (ruff) puis job `test` (pytest, `needs: lint`).
- `tests/` : 14 tests (analytics, provider Bloomberg, snapshot).
  - nominal : `test_calculate_period_return_nominal`
  - valeur connue : `test_calculate_period_return_known_value` (250 -> 262.5 = +5 %, `pytest.approx`)
  - cas limite : `test_calculate_period_return_single_row_is_zero`
  - erreur : `test_unsupported_ticker_raises`, `test_unknown_series_raises` (`pytest.raises(ValueError)`)
  - bonus : `@pytest.mark.parametrize` et `@pytest.fixture` (`aapl_prices`)
- `.github/workflows/release.yml` : appelle `ci.yml`, puis `version`, puis `tag`.
- `scripts/next_version.sh` : exécutable dans Git.
- Lint cassé volontairement : `import os` inutilisé -> règle **F401**.
- Test cassé volontairement : `-` remplacé par `+` dans `calculate_relative_performance`
  -> `test_calculate_relative_performance` échoue.
- Tags créés par le pipeline : v0.1.0, v0.2.0 (feat), v0.2.1 (fix) ; la PR docs ne crée pas de tag ;
  la PR `fix: wrong result in a function` est bloquée (CI rouge).

## Question 1 - Pourquoi `ruff format --check .` et pas `ruff format .` ?
`ruff format .` réécrirait les fichiers dans la machine de CI, puis ces modifications seraient
perdues à la fin du job : le job serait toujours vert et ne vérifierait rien. `--check` ne modifie
rien et renvoie un code d'erreur si un fichier n'est pas formaté, ce qui fait échouer le job.
La CI contrôle ; c'est au développeur de formater en local et de committer.

## Question 2 - `def check_result():` et la CI est verte : pourquoi est-ce un problème ?
pytest ne collecte que les fonctions dont le nom commence par `test_`. `check_result` n'est jamais
exécutée : la CI est verte alors que ce test ne vérifie rien (faux sentiment de sécurité).
Il faut la renommer `test_check_result`.

## Question 3 - Pourquoi `fetch-depth: 0` pour le job `version` seulement ?
Par défaut `actions/checkout` ne récupère que le dernier commit, sans les tags. Lint et tests n'ont
besoin que du code. Le job `version` doit lire les tags (`git describe --tags`) et les messages de
commit depuis le dernier tag (`git log vX..HEAD`) : sans tout l'historique il ne trouve aucun tag et
recalcule `v0.1.0` à chaque fois.

## Question 4 - Pourquoi `release.yml` appelle `ci.yml` avec `uses:` ?
- Une seule définition de la CI, pas de copie à maintenir en double.
- Le tag dépend de la CI dans le même run (`version` a `needs: ci`) : aucun tag si lint ou tests
  échouent sur main.
- Si `ci.yml` tournait aussi sur main, la CI tournerait deux fois, dans deux workflows séparés, et
  `release.yml` ne pourrait pas attendre son résultat.
