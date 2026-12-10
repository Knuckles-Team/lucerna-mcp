"""Import-time smoke test — every module in the package must import cleanly."""


def test_startup():
    import lucerna_mcp.api_client
    import lucerna_mcp.auth
    import lucerna_mcp.kg_ingest
    import lucerna_mcp.mcp.mcp_opensearch
    import lucerna_mcp.mcp_server
    import lucerna_mcp.models
