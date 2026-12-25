from app.retrival.retriver import retrieve_incidents
from app.rag.chain import llm, format_documents, extract_response

from langchain_google_genai.chat_models import GoogleAPIError
import time


# NODE 1: RETRIEVAL
def retrieve_node(state):

    question = state["question"]

    # Retrieve relevant incident documents
    documents = retrieve_incidents(question)

    return {
        "documents": documents,
        "retry_count": state.get("retry_count", 0) + 1
    }


# NODE 2: GENERATION
def generate_node(state):

    question = state["question"]
    documents = state["documents"]

    # Convert retrieved documents into context
    context = format_documents(documents)

    # Prepare prompt for Gemini
    messages = [
        (
            "system",
            """
            You are an AI incident troubleshooting assistant.

            Use ONLY the retrieved incident knowledge.
            Do not invent solutions.
            If evidence is insufficient, clearly state that.
            """
        ),
        (
            "human",
            f"""
            Incident reported by engineer:
            {question}

            Retrieved incident knowledge:
            {context}

            Analyze the incident using ONLY the retrieved knowledge.
            Provide a solution only if supported by the evidence.
            """
        )
    ]

    # Call Gemini with retry handling
    for attempt in range(3):

        try:
            response = llm.invoke(messages)

            answer = extract_response(response)

            return {
                "answer": answer
            }

        except GoogleAPIError:

            if attempt == 2:
                raise

            wait_time = 2 ** attempt

            print(
                f"Gemini API temporarily unavailable. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

# NODE 3: VALIDATE EVIDENCE
def validate_node(state):
    question = state["question"]
    documents = state["documents"]
    answer = state["answer"]

    # If no documents were retrieved, it is not supported
    if not documents:
        return {"is_supported": False}

    context = format_documents(documents)

    messages = [
        (
            "system",
            "You are a strict fact-checker. Reply with ONLY 'YES' or 'NO'.",
        ),
        (
            "human",
            f"""
            Question: {question}
            Retrieved Evidence: {context}
            Generated Answer: {answer}

            Is the Generated Answer fully supported by the Retrieved Evidence?
            Reply with ONLY YES or NO.
            """,
        ),
    ]

    response = llm.invoke(messages)
    result = extract_response(response).strip().upper()

    return {"is_supported": result.startswith("YES")}