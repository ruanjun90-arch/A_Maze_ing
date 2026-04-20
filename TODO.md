# 🌀 A-Maze-ing — Suivi de projet / 项目进度表

> **Équipe / 团队** : Junruan + Yoan
> **Dernière mise à jour / 最后更新** : 2026-04-20

---

## 📊 Vue d'ensemble / 总览

| Module | Responsable | Avancement | Status |
|---|---|---|---|
| `config_parser.py` | 🧑‍💻 Yoan | 0 / 6 | 🔴 À faire |
| `a_maze_ing.py` (glue) | 👩‍💻 Junruan | 0 / 5 | 🔴 À faire |
| `maze_generator.py` — génération | 👩‍💻 Junruan | 5 / 5 | 🟢 Fait (à raffiner) |
| `maze_generator.py` — sortie + BFS + validation | 👩‍💻 Junruan | 1 / 5 | 🟡 En cours |
| `pattern42.py` | 👩‍💻 Junruan | 1 / 1 | 🟢 Fait |
| Visualisation (ASCII ou MLX) | ❓ À décider | 0 / 5 | 🔴 À faire |
| Packaging `mazegen-*.whl` | ❓ À décider | 0 / 3 | 🔴 À faire |
| `README.md` | 🤝 Les deux | 0 / 6 | 🔴 À faire |
| `Makefile` | ❓ À décider | 0 / 5 | 🔴 À faire |

**Légende / 图例** : 🟢 Fait / 完成 &nbsp;&nbsp; 🟡 En cours / 进行中 &nbsp;&nbsp; 🔴 À faire / 待办 &nbsp;&nbsp; ⚠️ Bloqué / 卡住

---

## 🧩 Module 1 — `config_parser.py` (Yoan)

- [ ] Lire le fichier et ignorer les lignes `#` commentaires
- [ ] Parser chaque ligne en `KEY=VALUE`
- [ ] Convertir les types (`int`, `tuple`, `bool`)
- [ ] Valider les champs individuels (valeurs positives, format `x,y`, etc.)
- [ ] Retourner un `dict` conforme au contrat d'interface
- [ ] Lever `ValueError` avec un message clair en cas de problème

**Livrable / 交付物** : `parse_config(path: str) -> dict`

---

## 🔌 Module 2 — `a_maze_ing.py` (Junruan)

- [ ] Récupérer `config.txt` depuis `sys.argv`
- [ ] Appeler `parse_config()` (module de Yoan)
- [ ] Instancier `MazeGenerator` et appeler `generate()`
- [ ] Appeler `save_to_file()`
- [ ] Bloc `try/except` global avec messages d'erreur propres et `sys.exit(1)`

---

## 🏗️ Module 3 — `maze_generator.py` (Junruan)

### Déjà fait / 已完成
- [x] Classe `MazeGenerator` avec init
- [x] Encodage bitmask (N=1, E=2, S=4, W=8)
- [x] Recursive backtracker (`_carve`)
- [x] Intégration du motif « 42 » (sealed cells)
- [x] Ajout de loops quand `perfect=False`
- [x] `save_to_file` — partie hex du labyrinthe

### À faire / 待办
- [ ] **Validation métier** : `entry != exit`, dans les limites, motif « 42 » peut tenir
- [ ] **BFS — plus court chemin** entre entry et exit 🎯 *priorité haute*
- [ ] **Conversion du chemin** en chaîne `N/E/S/W`
- [ ] **Format de sortie complet** : ajouter ligne vide + entry + exit + path après le hex
- [ ] **Détection zones ouvertes 3×3** (interdit par le sujet)

### Bugs connus / 已知问题
- [ ] `_carve` récursif → risque `RecursionError` sur gros labyrinthes. À surveiller. / 递归深度问题，先记着

---

## 🎨 Module 4 — Visualisation (à répartir)

**Choix à faire ensemble** :
- [ ] ASCII terminal **ou** MiniLibX ?
- [ ] Afficher murs, entry, exit, chemin
- [ ] Interaction : régénérer, afficher/cacher chemin, changer couleurs
- [ ] Affichage spécial du motif « 42 » (optionnel)
- [ ] Qui code ce module ?

---

## 📦 Module 5 — Packaging `mazegen-*.whl` (à répartir)

- [ ] `pyproject.toml` ou `setup.py`
- [ ] Construction `.whl` ou `.tar.gz`
- [ ] Tester l'installation dans un `venv` frais
- [ ] Qui code ce module ?

---

## 📝 Module 6 — `README.md` (à faire ensemble)

- [ ] Description + goal
- [ ] Instructions d'installation et d'exécution
- [ ] Structure du fichier config
- [ ] Algorithme choisi + justification (Recursive Backtracker)
- [ ] Description du module réutilisable
- [ ] Gestion d'équipe : rôles, planning, retrospective, outils utilisés

---

## 🔨 Module 7 — `Makefile`

- [ ] `install` — installer les dépendances
- [ ] `run` — lancer le script principal
- [ ] `debug` — lancer avec `pdb`
- [ ] `lint` — `flake8 .` + `mypy` avec les flags requis
- [ ] `clean` — supprimer `__pycache__`, `.mypy_cache`

---

## 🤝 Décisions à prendre ensemble / 需要共同决定的事

- [ ] Type d'exception : `ValueError` natif ou `ConfigError` custom ?
- [ ] Clés inconnues dans config : ignorer, warn, ou raise ?
- [ ] Validation du chemin `OUTPUT_FILE` : côté parser ou generator ?
- [ ] Visualisation : ASCII ou MLX ? Qui code ?
- [ ] Packaging : qui code ?
- [ ] Makefile : qui code ?
- [ ] Stratégie Git : branches par module ? Pull requests ? Reviews ?

---

## 💬 Notes de sync / 同步笔记

*(À remplir après chaque sync / 每次同步后填写)*

**2026-04-20** :
- Première ébauche de la répartition proposée par Junruan
- En attente du retour de Yoan sur le contrat d'interface
