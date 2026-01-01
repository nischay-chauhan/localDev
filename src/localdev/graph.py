"""LangGraph workflow for LocalDev."""

from langgraph.graph import StateGraph, END

from .state import DevState
from .nodes import architect_node


def build_graph() -> StateGraph:
    workflow = StateGraph(DevState)
    
    workflow.add_node("architect", architect_node)
    
    workflow.set_entry_point("architect")
    workflow.add_edge("architect", END)
    
    return workflow


app = build_graph().compile()
