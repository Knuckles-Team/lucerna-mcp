# Lucerna

[Pages](https://knuckles-team.github.io/lucerna-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=lucerna-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/lucerna-mcp)](https://pypi.org/project/lucerna-mcp/) [![License](https://img.shields.io/pypi/l/lucerna-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/lucerna-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/lucerna-mcp/actions/workflows/connector.yml)

Search the knowledge graph's OpenSearch index and manage its indexes, aliases, ingest pipelines and document-level access rules, always as the person asking.

## What you can ask

- Is the search cluster healthy, and which aliases point at which indexes?
- Find the documents in the kg-current index that mention certificate renewal.
- Roll the kg-current alias over to a new index and show me the aliases afterwards.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Lucerna tools")`. Arbora serves this connector as the fleet server `lucerna-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `lucerna-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install lucerna-mcp
OPENSEARCH_URL=https://opensearch.example.com:9200 lucerna-mcp --transport stdio
```

## Example

Returns the cluster status and node count; nothing in the cluster changes.

```python
act(
    op="fleet.call",
    params={
        "server": "lucerna-mcp",
        "tool": "opensearch_cluster_health",
        "arguments": {},
    },
)
```

## Tools by purpose

14 tools; 5 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Search | Run a text (BM25) query against an index or index pattern, with the caller's own access rules applied. | none |
| Cluster health | Read the cluster status, node count and shard state. | none |
| Indexes | Create an index, merge new field mappings, change dynamic settings or delete an index. | `opensearch_create_index`, `opensearch_delete_index`, `opensearch_update_mapping`, `opensearch_update_settings` |
| Aliases and rollover | Read aliases, add, remove or swap them in one call, and roll an alias over to a new index. | `opensearch_manage_alias`, `opensearch_rollover` |
| Ingest pipelines | Read an ingest pipeline definition, or create or replace one. | `opensearch_ingest_pipeline_put` |
| Access rules | Read a role's document-level security rule, and apply a policy bundle that the policy pipeline rendered. | `opensearch_apply_dls_bundle` |
| Rebuild from the graph | Record a request to rebuild an index from the knowledge graph; it does not rebuild anything itself. | `opensearch_reindex_from_kg` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `OPENSEARCH_URL` | yes | The address of your OpenSearch cluster. |
| `OPENSEARCH_KEYCLOAK_CLIENT_ID` | no | The audience your identity provider issues tokens for when calls run as the signed-in person. |
| `OPENSEARCH_TLS_PROFILE` | no | The name of the TLS profile used to trust the cluster's certificate. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
