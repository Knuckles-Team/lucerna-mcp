# CONN-LUCERNA-MCP-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `lucerna-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `lucerna_mcp` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 1 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
pyproject.toml  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the design is the caller chain below.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001`: the scion_sdk.connector entry point lucerna-mcp in pyproject.toml resolves to lucerna_mcp/__init__.py::connector (line 89), which the lucerna-mcp console script (scion_sdk.cli:serve) serves; packaged content lives in lucerna_mcp/skills and lucerna_mcp/ontology, and the scion_sdk.prompt_providers entry point names lucerna_mcp.prompts.
2. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002`: the scion_sdk.connector entry point lucerna-mcp resolves to lucerna_mcp/__init__.py::connector, which serves lucerna_mcp/ontology/opensearch.ttl, lucerna_mcp/prompts and the declarations of lucerna_mcp/connector_contracts.py.
3. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003`: the lucerna-mcp console script serves lucerna_mcp/mcp/mcp_opensearch.py, which registers `opensearch_search` and calls lucerna_mcp/api/api_client_opensearch.py::OpenSearchApi.search.
4. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R004`: the ontology loader reads `lucerna_mcp/ontology/` at server start; the engine imports the served pack and finds no redeclared core term.
5. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R008`: MCP `prompts/list` -> `lucerna_mcp/prompts/lucerna-mcp-operator.json` served by the SDK from the package.
6. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R009`: MCP `prompts/list` -> `lucerna_mcp/prompts/lucerna-mcp-search-administrator.json` served by the SDK from the package.
7. `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R010`: MCP `prompts/list` -> `lucerna_mcp/prompts/lucerna-mcp-search-analyst.json` served by the SDK from the package.

## Cross-repo seams

none. The cited owner rows are library capabilities the connector calls in process; spec.md names them.
