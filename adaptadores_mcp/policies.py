ALLOWED_TOOLS = {"external_search"}


def validate_tool(tool_name: str) -> bool:
    return tool_name in ALLOWED_TOOLS
