
# Agent Platform — Architecture Overview

## Architecture style

Modular Monolith with Clean Architecture and Hexagonal Architecture principles.

## Applications

- Platform API: owns platform business logic and exposes REST APIs.
- MCP Gateway: exposes platform capabilities to MCP clients.
- Portal: provides the management interface.

## Principles

- Platform business logic belongs in the Platform API.
- MCP Gateway is an adapter, not a business logic host.
- Agents are independent implementations.
- Agent implementations do not depend on Platform API internals.
- Runtime orchestration must remain replaceable.

