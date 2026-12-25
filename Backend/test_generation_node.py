from app.workflow.nodes import retrieve_node, generate_node

state = {
    "question": "Oracle database connection is failing",
    "documents": [],
    "answer": "",
    "is_supported": False,
    "retry_count": 0
}

# First retrieve documents
result = retrieve_node(state)
state.update(result)

# Then generate an answer
result = generate_node(state)
state.update(result)

print("Generated Answer:")
print(state["answer"])