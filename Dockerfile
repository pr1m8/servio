FROM python:3.13-slim

WORKDIR /app
COPY . /app

RUN pip install pdm && pdm install --prod

CMD ["pdm", "run", "servio", "run", "examples.production_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
