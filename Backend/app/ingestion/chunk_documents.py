from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.ingestion.load_documents import documents


# 1. Create the text splitter
text_splitter = RecursiveCharacterTextSplitter(
 chunk_size=500,
 chunk_overlap=100,
 length_function=len,
 separators=["\n\n", "\n", " ", ""]
)


# 2. Split the loaded documents
chunks = text_splitter.split_documents(documents)
if __name__ == "__main__":
    print(f"\nTotal documents loaded: {len(documents)}")
    print(f"Total chunks created: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):
        print(f"\n--- Chunk {index} ---")
        print("Metadata:", chunk.metadata)
        print("Content:")
        print(chunk.page_content)
        print("Character count:", len(chunk.page_content))