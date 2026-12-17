# CONN-LUCERNA-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.data.lucerna-mcp — lucerna-mcp

Owner: lucerna-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `lucerna-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `lucerna-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The connector surface is complete (Priority: P2)

The fleet and the business agents rely on `lucerna-mcp` declaring its whole surface: an ontology that rolls up to the core ontology and tool-use contracts, links and prompts that name every tool.

**Acceptance Scenarios**:

1. **Given** the connector is built from the default branch, **When** the behaviour of row `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002` (surface completeness) is exercised, **Then** every ontology class reaches a core class, and every served tool is in a contract, a link and an agent prompt.

### User Story 3 - Search is text search only (Priority: P2)

The graph engine holds native vectors, so the search tier serves text (BM25) search and no vector or hybrid search.

**Acceptance Scenarios**:

1. **Given** the connector is built from the default branch, **When** the behaviour of row `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003` (text search only) is exercised, **Then** no vector, hybrid or k-NN plugin tool or client method remains.

### User Story 4 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- If `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: surface completeness.
- If `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003` is not met, its proving test fails: text search only.

## Requirements

- **FR-001**: Default content. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Surface completeness. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: Text search only. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003`.
- **FR-004**: The pack extends only the core ontology. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R004`.
- **FR-005**: Search tier operator agent. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R008`.
- **FR-006**: Search administrator agent: create, tune, alias, roll over and retire indexes and apply access policy. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R009`.
- **FR-007**: Search analyst agent: find indexed knowledge-graph content with lexical search. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R010`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The surface audit reports no gap for the ontology, contracts, links and prompts. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: No vector, hybrid or k-NN plugin tool or client method is served. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003`.
- **SC-004**: The served Turtle declares none of the listed core terms. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R004`.
- **SC-005**: The prompt `lucerna-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R008`.
- **SC-006**: The prompt `lucerna-mcp-search-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R009`.
- **SC-007**: The prompt `lucerna-mcp-search-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R010`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Cross-connector use cases

The search result classes join with the classes other fleet connectors serve through the shared key of the `source-citation-link` contract.

### CQ-1 Which captured page does a search result or a citation point at?

- Join keys: web-search connectors (lucerna-mcp, pulselink-mcp) serve SearchResult, webarchiver serves WebCapture, archivebox-api serves WebSnapshot
- OWL: SearchResult citesCapture LinkKey; WebCapture hasLinkKey LinkKey; core:citesCapture is derived over the shared key node
- SHACL: every capture with a URL carries exactly one hasLinkKey whose key matches url:<64 hex digits>
- UQL: SELECT ?r ?c WHERE { ?r core:citesCapture ?c . ?c a core:WebCapture }

### CQ-2 Is a page that a genealogy source cites already captured?

- Join keys: gramps-mcp serves Source, webarchiver serves WebCapture, archivebox-api serves WebSnapshot
- OWL: Source citesCapture LinkKey; WebSnapshot hasLinkKey LinkKey
- SHACL: a cited URL names at most one key node; the node carries the contract and key properties
- UQL: SELECT ?s ?c WHERE { ?s core:citesCapture ?c }

### CQ-3 Which pages are held by more than one capture connector?

- Join keys: webarchiver serves RenderedWebPage, archivebox-api serves WebSnapshot, lucerna-mcp serves SearchResult
- OWL: WebSnapshot hasLinkKey LinkKey; RenderedWebPage hasLinkKey LinkKey
- SHACL: both anchors reach the same linkkey node id for one canonical URL
- UQL: SELECT ?a ?b WHERE { ?a core:hasLinkKey ?k . ?b core:hasLinkKey ?k . FILTER(?a != ?b) }

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R004` | plan.md Production caller chain | T-004 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-005 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
