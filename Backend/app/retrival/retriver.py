from app.retrival.vector_store import vector_store

# Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "k": 3,
        "score_threshold": 0.45
    }
)


def retrieve_incidents(query: str):

    results = retriever.invoke(query)

    return results


if __name__ == "__main__":

    query = "My Oracle database connection is failing"

    results = retrieve_incidents(query)

    print("\nSearch Query:", query)
    print("\nRetrieved Incidents:", len(results))

    for index, document in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")
        print("Source:", document.metadata.get("source"))
        print("Content:")
        print(document.page_content)