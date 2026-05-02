# 🌀 A-Maze-ing — Suivi de projet / 项目进度表

> **Équipe / 团队** : Junruan + yoantoin

---

## 📊 Vue d'ensemble / 总览

| Module | Responsable | Avancement | Status |
|---|---|---|---|
| `config_parser.py` | 🧑‍💻 yoantoin | 6 / 6 | 🟢 Fait |
| `a_maze_ing.py` (glue) | 👩‍💻 Junruan | 5 / 5 | 🟢 Fait |
| `maze_generator.py` — génération | 👩‍💻 Junruan | 5 / 5 | 🟢 Fait|
| `maze_generator.py` — sortie + BFS + validation | 👩‍💻 Junruan | 5 / 5 | 🟢 Fait|
| `pattern42.py` | 👩‍💻 Junruan | 1 / 1 | 🟢 Fait |
| Visualisation (ASCII) | 🧑‍💻 yoantoin & 👩‍💻 Junruan | 5 / 5 | 🟢 Fait  |
| Packaging `mazegen-*.whl` | 👩‍💻 yoantoin | 0 / 3 | 🟡 En cours|
| `README.md` | 🤝 Les deux | 6 / 6 | 🟢 Fait |
| `Makefile` | 🧑‍💻 yoantoin | 5 / 5 | 🟢 Fait |

**Légende / 图例** : 🟢 Fait / 完成 &nbsp;&nbsp; 🟡 En cours / 进行中 &nbsp;&nbsp; 🔴 À faire / 待办 &nbsp;&nbsp; ⚠️ Bloqué / 卡住

---

## 🧩 Module 1 — `config_parser.py` (yoantoin)

- [x] Lire le fichier et ignorer les lignes `#` commentaires
- [x] Parser chaque ligne en `KEY=VALUE`
- [x] Convertir les types (`int`, `tuple`, `bool`)
- [x] Valider les champs individuels (valeurs positives, format `x,y`, etc.)
- [x] Retourner un `dict` conforme au contrat d'interface
- [x] Lever `ValueError` avec un message clair en cas de problème

**Livrable / 交付物** : `parse_config(path: str) -> dict`

---

## 🔌 Module 2 — `a_maze_ing.py` (Junruan)

- [x] Récupérer `config.txt` depuis `sys.argv`
- [x] Appeler `parse_config()` (module de Yoan)
- [x] Instancier `MazeGenerator` et appeler `generate()`
- [x] Appeler `save_to_file()`
- [x] Bloc `try/except` global avec messages d'erreur propres et `sys.exit(1)`

---

## 🏗️ Module 3 — `maze_generator.py` (Junruan)

- [x] Classe `MazeGenerator` avec init
- [x] Encodage bitmask (N=1, E=2, S=4, W=8)
- [x] Recursive backtracker (`_carve`)
- [x] Intégration du motif « 42 » (sealed cells)
- [x] Ajout de loops quand `perfect=False`
- [x] `save_to_file` — partie hex du labyrinthe
- [x] **Validation métier**: `entry != exit`, dans les limites, motif « 42 » peut tenir
- [x] **BFS — plus court chemin** entre entry et exit
- [x] **Conversion du chemin** en chaîne `N/E/S/W`
- [x] **Format de sortie complet** : ajouter ligne vide + entry + exit + path après le hex
- [x] **Détection zones ouvertes 3×3** (interdit par le sujet)
- [x] `_carve` récursif → risque `RecursionError` sur gros labyrinthes. À surveiller. / 递归深度问题，先记着

---

## 🎨 Module 4 — Visualisation (Junruan)

- [x] ASCII terminal
- [x] Afficher murs, entry, exit, chemin
- [x] Interaction : régénérer, afficher/cacher chemin, changer couleurs
- [x] Affichage spécial du motif « 42 » (optionnel)

---

## 📦 Module 5 — Packaging `mazegen-*.whl` (yoantoin)

- [ ] `pyproject.toml` ou `setup.py`
- [ ] Construction `.whl` ou `.tar.gz`
- [ ] Tester l'installation dans un `venv` frais

---

## 📝 Module 6 — `README.md` (à faire ensemble)

- [x] Description + goal
- [x] Instructions d'installation et d'exécution
- [x] Structure du fichier config
- [x] Algorithme choisi + justification (Recursive Backtracker)
- [x] Description du module réutilisable
- [x] Gestion d'équipe : rôles, planning, retrospective, outils utilisés

---

## 🔨 Module 7 — `Makefile` (yoantoin)

- [x] `install` — installer les dépendances
- [x] `run` — lancer le script principal
- [x] `debug` — lancer avec `pdb`
- [x] `lint` — `flake8 .` + `mypy` avec les flags requis
- [x] `clean` — supprimer `__pycache__`, `.mypy_cache`

---
