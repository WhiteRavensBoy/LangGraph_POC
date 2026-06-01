from langgraph.graph import StateGraph, START, END
from state import MeetingState
from nodes import (
    summarizer_node,
    action_item_node,
    decision_node
)

builder = StateGraph(MeetingState)

builder.add_node("summary", summarizer_node)
builder.add_node("actions", action_item_node)
builder.add_node("decision", decision_node)

builder.add_edge(START, "summary")
builder.add_edge("summary", "actions")
builder.add_edge("actions", "decision")
builder.add_edge("decision", END)

graph = builder.compile()

