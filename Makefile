PYTHON := $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
PIP := $(if $(wildcard .venv/bin/pip),.venv/bin/pip,pip)

.PHONY: install run debug clean lint lint-strict wheel help
PYTHON := $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
PIP := $(if $(wildcard .venv/bin/pip),.venv/bin/pip,pip)

.PHONY: install run debug clean lint lint-strict help

install:
	python3 -m venv .venv || true
	.venv/bin/pip install --upgrade pip setuptools wheel || true
#	@if [ -f ./wheel_package/mlx-2.2-py3-ubuntu-any.whl ]; then \
#		.venv/bin/pip install ./wheel_package/mlx-2.2-py3-ubuntu-any.whl; \
#	else \
#		echo "Required wheel mlx-2.2-py3-ubuntu-any.whl not found in project wheel package directory."; \
#		exit 1; \
#	fi
	@if [ -f requirements.txt ]; then \
		.venv/bin/pip install -r requirements.txt; \
	else \
		echo "No requirements.txt found; skipping package install"; \
	fi
	chmod +x ./a_maze_ing.py

run:
	$(PYTHON) a_maze_ing.py config.txt

debug:
	$(PYTHON) -m pdb a_maze_ing.py

clean:
	-find . -type d -name "__pycache__" -exec rm -rf {} + || true
	-rm -rf .mypy_cache .pytest_cache build dist *.egg-info || true

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

help:
	@echo "Targets: install run debug clean lint lint-strict"
  