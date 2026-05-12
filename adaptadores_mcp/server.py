from fastapi import FastAPI, HTTPException

from adaptadores_mcp.policies import validate_tool
from adaptadores_mcp.schemas import ToolRequest
from adaptadores_mcp.tools import external_search

app = FastAPI(title="MCP Adapter Server")


@app.post("/tool")
def execute_tool(payload: ToolRequest):
    if not validate_tool(payload.tool):
        raise HTTPException(status_code=403, detail="Tool not allowed")

    if payload.tool == "external_search":
        return external_search(payload.query)

    raise HTTPException(status_code=400, detail="Tool unsupported")
