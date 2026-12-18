"""CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R012: each operation is served once, as an opensearch_ tool."""

from __future__ import annotations

import json
from pathlib import Path

import anyio
import pytest
from fastmcp import Client
from scion_sdk.connector._serve import build_server

from lucerna_mcp.connector_contracts import CONTRACTS, EFFECTS, LINKS

pytestmark = pytest.mark.spec("CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R012")

PACKAGE = Path(__file__).resolve().parents[1] / "lucerna_mcp"
FIRST_GENERATION = (
    "cluster_health",
    "create_index",
    "update_mapping",
    "update_settings",
    "manage_alias",
    "get_aliases",
    "rollover",
    "delete_index",
    "search",
    "get_ingest_pipeline",
    "put_ingest_pipeline",
    "read_dls_rules",
    "apply_dls_bundle_rendering",
)


def _served() -> set[str]:
    async def listed() -> set[str]:
        _, mcp = build_server("lucerna_mcp", command_args=["--transport", "stdio"])
        async with Client(mcp) as client:
            return {tool.name for tool in await client.list_tools()}

    return anyio.run(listed)


def test_only_the_opensearch_tools_are_served() -> None:
    served = _served()
    assert not {f"lucerna_{name}" for name in FIRST_GENERATION} & served
    assert sorted(name for name in served if not name.startswith("opensearch_")) == []
    assert {
        "opensearch_cluster_health",
        "opensearch_search",
        "opensearch_apply_dls_bundle",
        "opensearch_reindex_from_kg",
    } <= served


def test_no_prompt_or_contract_names_a_removed_tool() -> None:
    named = {step.tool for contract in CONTRACTS for step in contract.steps}
    named |= {tool for link in LINKS for tool in link.tools}
    for prompt in sorted((PACKAGE / "prompts").glob("*.json")):
        agent = json.loads(prompt.read_text(encoding="utf-8"))["agent"]
        named |= set(agent["tools"]) | set(agent["guardrails"]["approval_required"])
    assert sorted(name for name in named if name.startswith("lucerna_")) == []


def test_every_served_tool_declares_its_effect() -> None:
    assert sorted(_served() - set(EFFECTS)) == []


#: Every tool the previous release served, as listed by its `tools/list`.
PREVIOUS_RELEASE = frozenset(
    (
        "lucerna_apply_dls_bundle_rendering",
        "lucerna_cluster_health",
        "lucerna_create_index",
        "lucerna_delete_index",
        "lucerna_get_aliases",
        "lucerna_get_ingest_pipeline",
        "lucerna_manage_alias",
        "lucerna_put_ingest_pipeline",
        "lucerna_read_dls_rules",
        "lucerna_rollover",
        "lucerna_search",
        "lucerna_update_mapping",
        "lucerna_update_settings",
        "opensearch_apply_dls_bundle",
        "opensearch_create_index",
        "opensearch_delete_index",
        "opensearch_get_aliases",
        "opensearch_ingest_pipeline_get",
        "opensearch_ingest_pipeline_put",
        "opensearch_manage_alias",
        "opensearch_read_dls_rules",
        "opensearch_reindex_from_kg",
        "opensearch_rollover",
        "opensearch_search",
        "opensearch_update_mapping",
        "opensearch_update_settings",
    )
)

#: Each retired tool and the served tools that replace it (empty: removed with no successor).
RETIRED = {
    "lucerna_apply_dls_bundle_rendering": ('opensearch_apply_dls_bundle',),
    "lucerna_cluster_health": ('opensearch_cluster_health',),
    "lucerna_create_index": ('opensearch_create_index',),
    "lucerna_delete_index": ('opensearch_delete_index',),
    "lucerna_get_aliases": ('opensearch_get_aliases',),
    "lucerna_get_ingest_pipeline": ('opensearch_ingest_pipeline_get',),
    "lucerna_manage_alias": ('opensearch_manage_alias',),
    "lucerna_put_ingest_pipeline": ('opensearch_ingest_pipeline_put',),
    "lucerna_read_dls_rules": ('opensearch_read_dls_rules',),
    "lucerna_rollover": ('opensearch_rollover',),
    "lucerna_search": ('opensearch_search',),
    "lucerna_update_mapping": ('opensearch_update_mapping',),
    "lucerna_update_settings": ('opensearch_update_settings',),
}


def test_retired_tool_names_point_to_their_successors() -> None:
    """No tool of the previous release is lost without a declared retirement and a served successor."""
    from scion_sdk.connector_builder.check_tool_parity import declared_retired_tools, lost_tools

    served = _served()
    repo = Path(__file__).resolve().parents[1]
    retired = declared_retired_tools(repo)
    assert retired == set(RETIRED)
    assert lost_tools(set(PREVIOUS_RELEASE), served, retired) == []
    assert lost_tools(set(PREVIOUS_RELEASE), served, set()) == sorted(RETIRED)
    assert not retired & served
    successors = {name for names in RETIRED.values() for name in names}
    assert sorted(successors - served) == []
