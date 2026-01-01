"""LangGraph workflow for LocalDev."""

from langgraph.graph import StateGraph, END

from .state import DevState
from .nodes import architect_node, coder_node, reviewer_node
from .tools import file_writer_node, syntax_checker_node


def build_graph() -> StateGraph:
    workflow = StateGraph(DevState)
    
    workflow.add_node("architect", architect_node)
    workflow.add_node("coder", coder_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("writer", file_writer_node)
    workflow.add_node("checker", syntax_checker_node)
    
    workflow.set_entry_point("architect")
    workflow.add_edge("architect", "coder")
    workflow.add_edge("coder", "reviewer")
    workflow.add_edge("reviewer", "writer")
    workflow.add_edge("writer", "checker")
    workflow.add_edge("checker", END)
    
    return workflow


app = build_graph().compile()
