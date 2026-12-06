.PHONY: setup check samples lesson01 test lint format

setup:
	uv sync

check:
	uv run python lessons/00_setup/check_env.py

samples:
	uv run python scripts/make_samples.py

lesson01:
	uv run python lessons/01_image_as_matrix/main.py

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .
