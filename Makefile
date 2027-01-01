PYTHON = .venv/bin/python
PIP = .venv/bin/pip
FLAKE8 = .venv/bin/flake8
MYPY = .venv/bin/mypy
CONFIG = config.txt

.PHONY: install run debug clean lint lint-strict test build

# Install project dependencies
install:
	$(PIP) install -r requirements-dev.txt

# Run the maze generator
run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

# Run with Python debugger
debug:
	$(PYTHON) -m pdb a_maze_ing.py $(CONFIG)

# Remove temporary files and caches
clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache .ruff_cache
	rm -rf build/ dist/ *.egg-info

# Mandatory 42 lint checks
lint:
	$(FLAKE8) . --exclude=.venv
	$(MYPY) . --exclude '(^|/)\.venv/' --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

# Optional strict lint checks
lint-strict:
	$(FLAKE8) . --exclude=.venv
	$(MYPY) . --exclude '(^|/)\.venv/' --strict
	
# Run unit tests
test:
	$(PYTHON) -m pytest tests/

# Build reusable mazegen package at repository root
build:
	$(PYTHON) -m build --wheel --outdir .