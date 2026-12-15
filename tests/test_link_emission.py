"""A search result joins the shared citation key as a reference (CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007)."""

from __future__ import annotations

from collections.abc import Mapping
from types import SimpleNamespace
from typing import Any

import pytest
from scion_sdk.ingest import ContractSource, load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import get_contract, key_node_id, normalize_key

CONTRACT = get_contract("source-citation-link")
SOURCE_ID = "search-results"
PACKAGE = "lucerna_mcp"
CONNECTOR = "lucerna-mcp"


def _record(rid: str, value: Any) -> dict[str, Any]:
    return {"_id": rid, "_index": "kg-current", "_source": {"url": value}}


def _wrap(records: list[dict[str, Any]]) -> Any:
    return {"hits": {"hits": records}}


class _Session:
    def __init__(self, records: list[dict[str, Any]]) -> None:
        self.records = records
        self.calls = 0

    async def tool_is_read_only(self, name: str) -> bool:
        return True

    async def call_tool(self, name: str, arguments: Mapping[str, Any]) -> Any:
        self.calls += 1
        return _wrap(self.records if self.calls == 1 else [])


class _Ingest:
    def __init__(self) -> None:
        self.batches: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.batches.append(changes)
        return SimpleNamespace(batch_digest=f"digest-{len(self.batches)}")


class _Checkpoints:
    def __init__(self) -> None:
        self.stored: dict[tuple[str, str], tuple[Any, int]] = {}

    async def load(self, connector: str, source_id: str) -> Any:
        return self.stored.get(
            (connector, source_id),
            (SourceCheckpointState(connector=connector, source_id=source_id), 0),
        )

    async def store(self, state: Any, version: int) -> int:
        self.stored[(state.connector, state.source_id)] = (state, version + 1)
        return version + 1


async def _sync(records: list[dict[str, Any]]) -> tuple[Any, Any]:
    declaration = load_declaration(PACKAGE)
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector=CONNECTOR,
        server=CONNECTOR,
        session=_Session(records),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="a" * 64),
    )
    report = await runner.sync(declaration.source(SOURCE_ID), mode="full")
    assert report.state == "completed", report.reason
    return report, ingest.batches[0]


@pytest.mark.spec("CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007")
def test_the_source_declares_the_reference_edge() -> None:
    spec = load_declaration(PACKAGE).source(SOURCE_ID)
    assert spec.record_type == "SearchResult"
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship, edge.target_field) == (
        "source-citation-link",
        "reference",
        "citesCapture",
        "_source.url",
    )


@pytest.mark.spec("CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007")
async def test_a_record_carries_the_normalized_key() -> None:
    cases = [
        [
            "hit-1",
            "HTTPS://Example.COM:443/Post/?utm_source=x#top",
            ["https://example.com/Post"],
        ],
        ["hit-2", "https://example.com/Post/", ["https://example.com/Post"]],
        ["hit-3", "https://example.org/other", ["https://example.org/other"]],
    ]
    report, changes = await _sync([_record(rid, value) for rid, value, _ in cases])
    expected: dict[str, set[str]] = {}
    for rid, _, keys in cases:
        expected[rid] = {
            key_node_id(CONTRACT, normalize_key(CONTRACT, k)) for k in keys
        }
    emitted: dict[str, set[str]] = {}
    for r in changes.relationships:
        if r.relationship == "citesCapture":
            emitted.setdefault(r.source.id, set()).add(r.target)
    assert emitted == expected
    nodes = {e.id: e for e in changes.entities if e.node_type == "LinkKey"}
    assert set(nodes) == set().union(*expected.values())
    for node in nodes.values():
        assert node.properties["contract"] == "source-citation-link"
        assert node.properties["key"].partition(":")[0] in CONTRACT.key_kinds
    assert report.link_refusals == 0


@pytest.mark.spec("CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007")
async def test_an_unusable_key_refuses_one_edge_not_the_run() -> None:
    report, changes = await _sync(
        [_record("ok-1", "https://example.com/a"), _record("bad-1", "not a url")]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples[:1]
    assert (sample.record_id, sample.code, sample.contract) == (
        "bad-1",
        "LINK_KEY_INVALID",
        "source-citation-link",
    )
    linked = {
        r.source.id for r in changes.relationships if r.relationship == "citesCapture"
    }
    assert linked == {"ok-1"}
    assert {e.id for e in changes.entities if e.node_type == "SearchResult"} >= {
        "ok-1",
        "bad-1",
    }
