PYTHON = .venv/bin/python
PIP = .venv/bin/pip
CONFIG = config.txt

.PHONY: install run debug clean lint lint-strict test build

install:
	$(PIP) install -r requirements-dev.txt

run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

debug:
	$(PYTHON) -m pdb a_maze_ing.py $(CONFIG)

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache .ruff_cache
	rm -rf build *.egg-info mazegen.egg-info

lint:
	.venv/bin/flake8 .
	.venv/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	.venv/bin/flake8 .
	.venv/bin/mypy . --strict

test:
	$(PYTHON) -m pytest tests/

build:
	$(PYTHON) -m build --wheel --outdir dist
