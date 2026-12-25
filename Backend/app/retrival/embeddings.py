import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings


# 1. Locate backend directory
BACKEND_DIR = Path(__file__).resolve().parents[2]


# 2. Load environment variables
load_dotenv(BACKEND_DIR / ".env")


# 3. Check API key
if not os.getenv("GOOGLE_API_KEY"):
 raise ValueError("GOOGLE_API_KEY not found")


# 4. Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
 model="gemini-embedding-001"
)


# 5. Test only when this file is executed directly
if __name__ == "__main__":

 text = "Oracle database connection failure"

 vector = embeddings.embed_query(text)

 print("Original text:", text)
 print("Vector dimensions:", len(vector))
 print("First five values:", vector[:5])