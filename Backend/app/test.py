from langchain_google_genai import ChatGoogleGenerativeAI

print("Initializing Gemini...", flush=True)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0,
    timeout=30,
    max_retries=0
)

print("Sending test request...", flush=True)

response = llm.invoke("Say hello in one sentence.")

print("Response received!", flush=True)
print(response.content)