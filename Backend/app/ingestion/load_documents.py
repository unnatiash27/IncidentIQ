from pathlib import Path

from langchain_community.document_loaders import (
 DirectoryLoader,
 TextLoader
)


# 1. Find the backend directory
BACKEND_DIR = Path(__file__).resolve().parents[2]


# 2. Locate the incident dataset folder
INCIDENTS_DIR = BACKEND_DIR / "data" / "incidents"


# 3. Check whether the folder exists
if not INCIDENTS_DIR.exists():
 raise FileNotFoundError(
 f"Incident directory not found: {INCIDENTS_DIR}"
 )

 
# 4. Create the document loader
loader = DirectoryLoader(
 path=str(INCIDENTS_DIR),
 glob="**/*.md",
 loader_cls=TextLoader,
 loader_kwargs={"encoding": "utf-8"},
 show_progress=True
)


# 5. Load all incident documents
documents = loader.load()

if __name__ == "__main__":
    print(f"\nTotal documents loaded: {len(documents)}")

    for index, document in enumerate(documents, start=1):
        print(f"\n--- Document {index} ---")
        print("Metadata:", document.metadata)
        print("Content:")
        print(document.page_content)