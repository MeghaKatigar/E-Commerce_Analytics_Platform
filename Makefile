.RECIPEPREFIX = >
.PHONY: setup up down reset ps logs init test bucket

setup:
> uv sync
> pre-commit install
up:
> docker compose up -d
down:
> docker compose down
reset:
> docker compose down -v
ps:
> docker ps
logs:
> docker compose logs -f --tail 100
lint:
> pre-commit run --all-files
test:
> uv run pytest -q
bucket:
> uv run python infra/create_bucket.py

