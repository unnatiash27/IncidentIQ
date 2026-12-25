from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.retrival.retriver import retrieve_incidents
from app.rag.prompts import SYSTEM_PROMPT

load_dotenv(override=True)

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
    timeout=20,
    max_retries=0
)


def format_documents(documents):
    """Convert retrieved documents into readable context."""

    formatted_chunks = []

    for index, document in enumerate(documents, start=1):
        source = document.metadata.get("source", "Unknown source")

        chunk = f"""
Chunk {index}
Source: {source}

Content:
{document.page_content}
"""
        formatted_chunks.append(chunk)

    return "\n\n".join(formatted_chunks)


def extract_response(response):
    """Extract readable text from Gemini response."""

    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                text_parts.append(block.get("text", ""))

        return "\n".join(text_parts)

    return str(content)


def run_rag(query: str):

    # Step 1: Retrieve incidents
    documents = retrieve_incidents(query)

    # Step 2: Handle empty retrieval
    if not documents:
        return {
            "question": query,
            "answer": (
                "No relevant incident documentation was found. "
                "I cannot provide a verified solution."
            ),
            "sources": []
        }

    # Step 3: Format retrieved documents
    context = format_documents(documents)

    # Step 4: Prepare Gemini messages
    messages = [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            f"""
Incident reported by engineer:
{query}

Retrieved incident knowledge:
{context}

Instructions:
1. Use ONLY the retrieved incident knowledge.
2. Do not assume that two incidents are identical.
3. Clearly distinguish confirmed evidence from possibilities.
4. If the evidence does not sufficiently match the reported
   incident, do not provide unsupported troubleshooting steps.
5. Explain what additional information is required.
"""
        )
    ]

    # Step 5: Invoke Gemini
    response = llm.invoke(messages)

    # Step 6: Extract clean response
    answer = extract_response(response)

    # Step 7: Extract sources
    sources = list(set(
        document.metadata.get("source", "Unknown source")
        for document in documents
    ))

    # Step 8: Return result
    return {
        "question": query,
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    incident = input("Enter the incident you are facing: ")

    result = run_rag(incident)

    print("\n--- INCIDENT ---")
    print(result["question"])

    print("\n--- AI SOLUTION ---")
    print(result["answer"])

    print("\n--- SOURCES ---")

    for source in result["sources"]:
        print(source)