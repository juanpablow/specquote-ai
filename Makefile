.PHONY: setup db dev test test-all lint

setup:
	test -f .env || cp .env.example .env
	cd backend && uv sync

db:
	docker compose up -d --wait db

dev: db
	cd backend && uv run uvicorn specquote.main:app --reload

test:
	cd backend && uv run pytest -m "not integration"

test-all: db
	cd backend && uv run pytest

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .
