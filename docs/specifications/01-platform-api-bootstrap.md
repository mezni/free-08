
# 01 — Platform API Bootstrap

**Project:** agent-platform  
**Step:** 01  
**Version:** 0.1.1  
**Branch:** feature/01-platform-api-bootstrap  
**Status:** In progress

## 1. Objective

Establish the initial Platform API application using FastAPI.

## 2. Scope

Included:

- FastAPI application factory.
- Application bootstrap.
- ASGI entrypoint.
- Health endpoint.
- OpenAPI documentation.
- Integration tests.

Excluded:

- Database connectivity.
- Authentication.
- Agent Registry.
- Execution management.
- Business modules.

## 3. Architecture

### Application bootstrap

`bootstrap.py` is the composition root responsible for
constructing the application and registering its components.

### API entrypoint

`entrypoints/api/main.py` exposes the ASGI application.

### API routers

Routers handle HTTP-specific concerns and delegate business
operations to application use cases.

### Health router

The health router exposes the initial application availability endpoint.

## 4. Implemented files

| File | Responsibility |
|---|---|
| bootstrap.py | Application composition |
| entrypoints/api/main.py | ASGI entrypoint |
| routers/health.py | Health endpoint |
| tests/integration/test_health.py | HTTP integration tests |

## 5. API contract

### GET /health

Successful response:

```json
{
  "status": "ok",
  "service": "platform-api"
}
```

HTTP status: 200.

This endpoint checks application availability only.
It does not verify database or agent runtime health.

## 6. Installation

```bash
uv sync --all-packages --all-groups
```

## 7. Execution

```bash
uv run --package platform-api uvicorn \
  agent_platform.entrypoints.api.main:app \
  --reload
```

## 8. Testing

```bash
uv run pytest apps/platform-api/tests/integration -v
uv run ruff check .
```

## 9. Acceptance criteria

- [ ] Application is created through create_application().
- [ ] FastAPI exposes GET /health.
- [ ] Health endpoint returns HTTP 200.
- [ ] OpenAPI documentation is available.
- [ ] Integration tests pass.
- [ ] Ruff validation passes.
- [ ] Project version is 0.1.1.
- [ ] Documentation is updated.

## 10. Version history

Previous version: 0.1.0  
Current version: 0.1.1

## 11. Git

Branch: feature/01-platform-api-bootstrap  
Target: main

A Pull Request is required before merging.

