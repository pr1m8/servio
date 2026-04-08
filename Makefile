.PHONY: up down app test lint coverage docs docs-serve urls build-app

up:
	docker compose -f infra/compose.yaml up -d

down:
	docker compose -f infra/compose.yaml down -v

app:
	pdm run servio run examples.production_api.main:app --reload

build-app:
	docker build -t servio:local .

test:
	pdm run pytest

lint:
	pdm run python -m compileall src examples tests

coverage:
	pdm run pytest --cov=servio --cov-report=term-missing --cov-report=html

docs:
	pdm run mkdocs build

docs-serve:
	pdm run mkdocs serve

urls:
	@echo "App: http://localhost:8000"
	@echo "Metrics: http://localhost:8000/metrics"
	@echo "Grafana: http://localhost:3000"
	@echo "Jaeger: http://localhost:16686"
	@echo "Prometheus: http://localhost:9090"
	@echo "MinIO: http://localhost:9001"
