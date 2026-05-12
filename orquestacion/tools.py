try:
    from langchain.tools import tool
except Exception:
    def tool(fn):
        return fn


@tool
def weather_tool(city: str) -> str:
    return f"El clima en {city} es soleado."
