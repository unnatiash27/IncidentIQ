from pathlib import Path

from langchain_chroma import Chroma

from app.ingestion.chunk_documents import chunks
from app.retrival.embeddings import embeddings


# 1. Locate backend directory
BACKEND_DIR = Path(__file__).resolve().parents[2]


# 2. Define ChromaDB storage location
CHROMA_DIR = BACKEND_DIR / "chroma_db"


# 3. Create ChromaDB vector store
vector_store = Chroma(
 collection_name="incident_knowledge",
 embedding_function=embeddings,
 persist_directory=str(CHROMA_DIR)
)

if __name__ == "__main__":
    
# 4. Generate unique IDs for chunks
    ids = [
    f"incident-chunk-{index}"
     for index in range(len(chunks))
    ]   


# 5. Store chunks in ChromaDB
    vector_store.add_documents(
    documents=chunks,
    ids=ids
    )   


    print("\nDocuments successfully stored in ChromaDB!")
    print("Total chunks stored:", len(chunks))


# 6. Test semantic search
    query = "Why is my Oracle database connection failing?"

    results = vector_store.similarity_search(
    query=query,
    k=3
    )


# 7. Display retrieved incidents
    print("\nSearch Query:", query)

    for index, document in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")

        print("Metadata:", document.metadata)

        print("Content:")
        print(document.page_content)