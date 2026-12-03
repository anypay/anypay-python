PYTHON ?= python3

.PHONY: check install lint format typecheck test build
check: lint typecheck test build

install:
	$(PYTHON) -m pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .

format:
	ruff format .
	ruff check --fix .

typecheck:
	mypy

test:
	pytest

build:
	rm -rf dist
	$(PYTHON) -m build
