# Contributing

## Setup

```bash
pdm install -G dev -G db -G redis -G observability -G storage
cp .env.example .env
make up
make app
```

## Development notes

- Keep public APIs typed.
- Prefer Pydantic settings and models for configuration.
- Keep side-effect-heavy code isolated from pure models and helpers.
- Maintain import-safety when optional extras are not installed.
- Add tests for decorators and middleware behavior.
