from app.workflow.nodes import retrieve_node, generate_node, validate_node

state = {
    "question": "Oracle database connection is failing",
    "documents": [],
    "answer": "",
    "is_supported": False,
    "retry_count": 0
}

# Step 1: Retrieve documents
result = retrieve_node(state)
state.update(result)

# Step 2: Generate answer
result = generate_node(state)
state.update(result)

# Step 3: Validate answer against retrieved docs
result = validate_node(state)
state.update(result)

print("Generated Answer:")
print(state["answer"])
print("\nIs Supported:", state["is_supported"])