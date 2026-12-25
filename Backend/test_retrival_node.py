from app.workflow.nodes import retrieve_node

state = {
    "question": "Oracle database connection is failing",
    "documents": [],
    "answer": "",
    "is_supported": False,
    "retry_count": 0
}

result = retrieve_node(state)

print("Retrieved documents:", result["documents"])
print("Retry count:", result["retry_count"])