
# 00 — Project Foundation

**Project:** agent-platform  
**Step:** 00.1  
**Version:** 0.1.0  
**Branch:** feature/00-project-foundation  
**Status:** In progress

## 1. Objective

Establish the technical foundation of Agent Platform.

This step creates the Git repository structure, Python workspace,
application packages, development tools, and initial documentation.

No business functionality is implemented in this step.

## 2. Architecture decisions

### 2.1 Repository

Use a monorepo containing:

- Platform API
- MCP Gateway
- Portal
- Agent SDK
- Independent agents
- Configuration
- Evaluations
- Infrastructure
- Documentation

Only the Python application foundations are created in this step.

### 2.2 Python workspace

Use uv to manage:

- Python versions
- Dependencies
- Workspace packages
- Application execution

The root project coordinates the workspace but is not an installable package.

### 2.3 Application boundaries

Platform API and MCP Gateway are independent Python packages.

MCP Gateway communicates with Platform API through its API.
It must not implement platform business rules.

### 2.4 Architecture

Platform Core will follow:

- Modular Monolith
- Clean Architecture
- Hexagonal Architecture
- Dependency Inversion
- Explicit module boundaries

## 3. Technology decisions

| Concern | Technology |
|---|---|
| Python | 3.12 |
| Dependency management | uv |
| REST API | FastAPI |
| MCP | FastMCP |
| HTTP client | HTTPX |
| YAML configuration | PyYAML |
| Testing | Pytest |
| Linting | Ruff |
| Packaging | Hatchling |

## 4. Deliverables

- Root Python workspace.
- Platform API package.
- MCP Gateway package.
- Git configuration.
- Python version configuration.
- README.
- Project specification.

## 5. Installation

```bash
uv python install 3.12
uv python pin 3.12
uv sync --all-packages
```

## 6. Validation

```bash
uv run python --version

uv run python -c \
"import fastapi, yaml, fastmcp, httpx; print('Dependencies OK')"

uv run python -c \
"import platform_api, mcp_gateway; print('Packages OK')"

uv run ruff check .
```

## 7. Acceptance criteria

- [ ] Git repository initialized.
- [ ] Main branch created.
- [ ] Implementation branch created.
- [ ] Python 3.12 configured.
- [ ] uv workspace resolves successfully.
- [ ] Platform API package installs.
- [ ] MCP Gateway package installs.
- [ ] Dependencies import successfully.
- [ ] Documentation is present.
- [ ] Ruff validation passes.

## 8. Versioning

Initial version: 0.1.0.

The project version will increment at every subsequent implementation step.

## 9. Git workflow

Implementation branch: feature/00-project-foundation

Target branch: main

Pull Request required before merging.

