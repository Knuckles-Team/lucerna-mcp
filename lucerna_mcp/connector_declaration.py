"""What Lucerna provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Search the knowledge graph's OpenSearch index and manage its indexes, aliases, "
        "ingest pipelines and document-level access rules, always as the person asking."
    ),
    asks=(
        "Is the search cluster healthy, and which aliases point at which indexes?",
        "Find the documents in the kg-current index that mention certificate renewal.",
        "Roll the kg-current alias over to a new index and show me the aliases afterwards.",
    ),
    example=ProfileExample(
        tool="opensearch_cluster_health",
        arguments={},
        text="Returns the cluster status and node count; nothing in the cluster changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Search",
            can_do="Run a text (BM25) query against an index or index pattern, with the caller's own access rules applied.",
            tools=("opensearch_search",),
        ),
        ProfilePurpose(
            purpose="Cluster health",
            can_do="Read the cluster status, node count and shard state.",
            tools=("opensearch_cluster_health",),
        ),
        ProfilePurpose(
            purpose="Indexes",
            can_do="Create an index, merge new field mappings, change dynamic settings or delete an index.",
            tools=(
                "opensearch_create_index",
                "opensearch_update_mapping",
                "opensearch_update_settings",
                "opensearch_delete_index",
            ),
        ),
        ProfilePurpose(
            purpose="Aliases and rollover",
            can_do="Read aliases, add, remove or swap them in one call, and roll an alias over to a new index.",
            tools=(
                "opensearch_get_aliases",
                "opensearch_manage_alias",
                "opensearch_rollover",
            ),
        ),
        ProfilePurpose(
            purpose="Ingest pipelines",
            can_do="Read an ingest pipeline definition, or create or replace one.",
            tools=("opensearch_ingest_pipeline_*",),
        ),
        ProfilePurpose(
            purpose="Access rules",
            can_do="Read a role's document-level security rule, and apply a policy bundle that the policy pipeline rendered.",
            tools=("opensearch_read_dls_rules", "opensearch_apply_dls_bundle"),
        ),
        ProfilePurpose(
            purpose="Rebuild from the graph",
            can_do="Record a request to rebuild an index from the knowledge graph; it does not rebuild anything itself.",
            tools=("opensearch_reindex_from_kg",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="OPENSEARCH_URL",
            required=True,
            meaning="The address of your OpenSearch cluster.",
            example="https://opensearch.example.com:9200",
        ),
        ProfileSetting(
            name="OPENSEARCH_KEYCLOAK_CLIENT_ID",
            required=False,
            meaning="The audience your identity provider issues tokens for when calls run as the signed-in person.",
            example="opensearch",
        ),
        ProfileSetting(
            name="OPENSEARCH_TLS_PROFILE",
            required=False,
            meaning="The name of the TLS profile used to trust the cluster's certificate.",
            example="internal-ca",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Lucerna",
    profile=PROFILE,
)
