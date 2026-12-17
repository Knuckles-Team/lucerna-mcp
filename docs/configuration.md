# Configuration

The code (`auth.py`, `mcp/mcp_opensearch.py`, `kg_ingest.py`) is the source of
truth; `.env.example`, every `mcp_config*.json`, `docker/*compose*.yml`, and the
table below must all match it exactly (enforced by
`python -m scion_sdk.mcp.check_env_var_drift --check`).

## Settings

| Setting | Required | Notes |
|---|---|---|
| `OPENSEARCH_URL` | recommended | Bare OpenSearch origin. Defaults to `http://localhost:9200`. |
| `ENABLE_DELEGATION` | yes | Must be `True`: this package has no other credential path. |
| `OIDC_CONFIG_URL` | yes | OIDC discovery document URL (shared scion-sdk MCP surface). |
| `OIDC_CLIENT_ID` / `OIDC_CLIENT_SECRET_REF` | yes | Confidential client used for the RFC 8693 token exchange. |
| `OPENSEARCH_KEYCLOAK_CLIENT_ID` | no | Audience of the delegated token. Defaults to `opensearch`; an audience passed at MCP startup takes precedence. |
| `OPENSEARCH_TLS_PROFILE` / `OPENSEARCH_TLS_PROFILE_REF` | no | Named outbound TLS trust policy. Certificate verification stays on. |
| `OPENSEARCHTOOL` | no | Toggle for the index, search, pipelines and security tools. Default `True`; set `False` to disable them. |
| `INGESTTOOL` | no | Toggle for `opensearch_reindex_from_kg`. Default `True`. |
| `MCP_TOOL_MODE` | no | Tool surface: `intent`, `condensed`, `verbose` or `both` (inherited from scion-sdk). |

Transport, port, telemetry and authorization settings shared by every connector
come from the SDK (see the scion-sdk documentation).

Limits: `opensearch_search` is BM25 text search only and returns at most 100
hits per call, whatever size is requested.

Minimal stdio client configuration (fill the secret reference through your
launcher; never inline a secret):

```json
{
  "mcpServers": {
    "lucerna-mcp": {
      "command": "uv",
      "args": ["run", "lucerna-mcp"],
      "env": {
        "OPENSEARCH_URL": "https://opensearch.example.com:9200",
        "ENABLE_DELEGATION": "True",
        "OIDC_CONFIG_URL": "https://idp.example.com/realms/example/.well-known/openid-configuration",
        "OIDC_CLIENT_ID": "<client id>",
        "OIDC_CLIENT_SECRET_REF": "<secret reference>",
        "OPENSEARCH_KEYCLOAK_CLIENT_ID": "opensearch"
      }
    }
  }
}
```

## Delegation is not optional

Unlike most fleet packages, `lucerna-mcp` has **no fixed/service-credential
fallback**. `ENABLE_DELEGATION=True` plus a working `OIDC_CONFIG_URL` /
`OIDC_CLIENT_ID` / `OIDC_CLIENT_SECRET_REF` are required for ANY tool in this
package to authenticate — a `search`, `security`, or `index` call made
without a valid delegated principal token raises rather than silently
falling back to something that will work but bypass document-level
security.

## `OPENSEARCH_KEYCLOAK_CLIENT_ID`

The audience the caller's own MCP-session token is exchanged for (RFC 8693).
Defaults to `opensearch`, matching the Keycloak `homelab`-realm client
provisioned for OpenSearch (`services/opensearch/AGENTS.md`'s W04 note). A
valid token for this audience carries the `roles` claim OpenSearch's
`openid_auth_domain` maps directly to its own backend roles.

## TLS

`OPENSEARCH_TLS_PROFILE`/`OPENSEARCH_TLS_PROFILE_REF` select a named outbound
TLS trust policy (via `scion_sdk.core.transport_security`). The
homelab's internal CA (`homelab-arpa-ca`) is trusted fleet-wide via the
`homelab-ca-bundle` ConfigMap mount; OpenSearch itself stop its own TLS
at `:9200` (the security plugin refuses to run without it) and the ingress
re-encrypts rather than offloading to plain HTTP.

## No vector search

The graph engine holds native vectors. Do not add a vector or hybrid tool to this package.
