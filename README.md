
# Agent Platform

**Version:** 0.1.0

An enterprise platform for discovering, developing, publishing, executing,
and governing shared and specialized AI agents.

## Product vision

Agent Platform complements GitHub Copilot by providing a governed environment
for enterprise agent development, discovery, reuse, and execution.

## Main capabilities

- Discover and reuse enterprise agents.
- Develop agents using a reusable SDK.
- Publish and manage agent versions.
- Invoke agents through MCP.
- Apply centralized security policies and guardrails.
- Track executions and inspect traces.
- Evaluate agent quality and reliability.
- Manage agent lifecycle and governance.

## Architecture

The platform follows:

- Modular Monolith for Platform Core.
- Clean Architecture.
- Hexagonal Architecture.
- API-first integration.
- Independent MCP Gateway.
- Reusable Agent SDK.
- Independently packaged agents.

## Applications

| Application | Responsibility |
|---|---|
| Platform API | Business logic, governance and execution |
| MCP Gateway | MCP tools and external client integration |
| Portal | Agent management and execution observability |
| Agent SDK | Reusable agent development contracts |

## Technology stack

- Python 3.12
- uv
- FastAPI
- FastMCP
- React
- TypeScript
- PostgreSQL (planned)
- Docker (planned)

## Development setup

Install Python:

```bash
uv python install 3.12
uv python pin 3.12
```

Install workspace dependencies:

```bash
uv sync --all-packages
```

Run tests:

```bash
uv run pytest
```

Run lint:

```bash
uv run ruff check .
```

## Documentation

See the `docs/` directory.

## Version

Current version: 0.1.0

