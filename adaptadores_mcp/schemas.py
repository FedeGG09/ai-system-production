from pydantic import BaseModel


class ToolRequest(BaseModel):
    tool: str
    query: str
