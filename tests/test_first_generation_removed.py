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
