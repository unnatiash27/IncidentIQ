from langgraph.graph import StateGraph, END

from app.workflow.state import IncidentState
from app.workflow.nodes import retrieve_node, generate_node, validate_node


# Decide what to do after validating the answer
def should_retry(state: IncidentState):
    if state["is_supported"]:
        return "end"
    if state.get("retry_count", 0) < 2:
        return "retry"
    return "end"


# Build the workflow graph
workflow = StateGraph(IncidentState)

# Add nodes
workflow.add_node("retrieve", retrieve_node)
workflow.add_node("generate", generate_node)
workflow.add_node("validate", validate_node)

# Connect nodes in order
workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", "validate")

# Conditional edge: finish if supported, retry once if not
workflow.add_conditional_edges(
    "validate",
    should_retry,
    {
        "retry": "retrieve",
        "end": END,
    }
)

# Compile the graph
incident_graph = workflow.compile()


def run_incident_graph(question: str):
    initial_state = {
        "question": question,
        "documents": [],
        "answer": "",
        "is_supported": False,
        "retry_count": 0
    }
    return incident_graph.invoke(initial_state)


if __name__ == "__main__":
    result = run_incident_graph("Oracle database connection is failing")
    print("\n--- FINAL ANSWER ---")
    print(result["answer"])
    print("\nIs Supported:", result["is_supported"])
    print("Retry Count:", result["retry_count"])