from agente.nodes import agent_node
from agente.state import AgentState


def build_graph():
    try:
        from langgraph.graph import END, StateGraph
    except Exception as exc:
        raise RuntimeError("Falta langgraph.") from exc

    workflow = StateGraph(AgentState)
    workflow.add_node("agent", agent_node)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


try:
    graph = build_graph()
except Exception:
    graph = None
