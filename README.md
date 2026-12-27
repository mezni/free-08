
# Agent Platform

Enterprise Agent Platform.

## Requirements

- Python 3.12
- uv

## Installation

```bash
uv sync --all-packages --all-groups
```

## Run Platform API

```bash
uv run --package platform-api uvicorn \
  agent_platform.entrypoints.api.main:app \
  --reload
```

## Tests

```bash
uv run pytest
```

## API

- Health: http://127.0.0.1:8000/health
- Swagger: http://127.0.0.1:8000/docs

