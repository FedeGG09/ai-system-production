from adaptadores_mcp.policies import validate_tool


def test_validate_tool():
    assert validate_tool("external_search") is True
    assert validate_tool("bad_tool") is False
