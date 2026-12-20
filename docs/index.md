# OpenSearch

Searches OpenSearch indexes and manages their mappings, aliases, settings, ingest pipelines, and document-level security rules.

**Ask your agent**

- How many documents match this search query?
- Which indexes have no alias yet?
- Is the cluster health green or yellow?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="OpenSearch tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install lucerna-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `lucerna_apply_dls_bundle_rendering`, `lucerna_create_index`, `lucerna_delete_index`, `lucerna_manage_alias`.
