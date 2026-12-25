# IncidentIQ — AI Incident Management & Troubleshooting Copilot

**IncidentIQ** is an AI-powered troubleshooting assistant built with **RAG (Retrieval-Augmented Generation)** and **LangGraph**. Engineers can describe a technical incident, and the system retrieves matching historical runbooks, generates a root-cause analysis with step-by-step resolution instructions, validates the answer against retrieved evidence, and cites the exact source files used.

---

## How I Built It (Architecture & Tech Stack)

The project follows a decoupled **FastAPI backend** and a lightweight **HTML/CSS/JS frontend**:

- **Document Ingestion:** Loads structured incident runbooks (`Backend/data/incidents/INC1.md` – `INC5.md`) using LangChain's `DirectoryLoader` and splits them into overlapping chunks (`chunk_size=500`, `chunk_overlap=100`).
- **Vector Retrieval:** Embeds chunks using **`gemini-embedding-001`** and stores them in a persistent **ChromaDB** collection (`incident_knowledge`). Queries run with a similarity score threshold (`k=3`, `score_threshold=0.45`).
- **Stateful LangGraph Workflow:** Orchestrates three nodes in `Backend/app/workflow/graph.py`:
  1. **`retrieve`** — Fetches the most relevant historical incident chunks from ChromaDB.
  2. **`generate`** — Sends the query and retrieved context to **`gemini-3.5-flash-lite`** with strict grounding prompts and retry/backoff handling.
  3. **`validate`** — Fact-checks the generated answer against the retrieved evidence (`YES`/`NO`). If unsupported, a conditional edge retries retrieval (up to a configured limit) before returning.
- **API Layer:** Built with **FastAPI** (`Backend/main.py`) exposing `GET /health` and `POST /api/troubleshoot` with Pydantic request/response schemas and CORS enabled.
- **Frontend UI:** Single-page interface (`Frontend/index.html`) featuring a live API status pill, one-click sample incident chips, Markdown rendering, copy-to-clipboard, source citation tags, and recent query history.

### Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, Pydantic
- **AI / RAG:** LangChain, LangGraph, Google Gemini (`gemini-3.5-flash-lite`, `gemini-embedding-001`), ChromaDB
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

---

## Project Structure

```text
IncidentIQ/
├── Backend/
│   ├── app/
│   │   ├── ingestion/       # Document loading & chunking
│   │   ├── rag/             # Prompts & Gemini LLM chain
│   │   ├── retrival/        # Embeddings, ChromaDB vector store, retriever
│   │   └── workflow/        # LangGraph state, nodes, and compiled graph
│   ├── chroma_db/           # Persisted ChromaDB vector database
│   ├── data/incidents/      # Sample historical incident runbooks (INC1–INC5)
│   ├── main.py              # FastAPI server & /api/troubleshoot endpoint
│   └── requirements.txt     # Python dependencies
├── Frontend/
│   └── index.html           # Web interface
└── README.md
```

---

## Steps to Run Locally

### 1. Clone the repository
```bash
git clone [https://github.com/unnatiash27/IncidentIQ.git](https://github.com/unnatiash27/IncidentIQ.git)
cd IncidentIQ
```

### 2. Set up the Backend
```bash
cd Backend
python -m venv venv
```

Activate the virtual environment:
- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configure your API key
Create a `.env` file inside `Backend/` and add your Google AI Studio API key:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Start the FastAPI server
```bash
uvicorn main:app --reload
```
- API root: `http://127.0.0.1:8000`
- Interactive Swagger docs: `http://127.0.0.1:8000/docs`

### 5. Open the Frontend
Keep the backend terminal running, then open **`Frontend/index.html`** directly in your browser (or serve it with `python -m http.server 5500` inside `Frontend/`). Once the top-right pill shows **API Online**, click any sample incident chip or type your own error and click **Analyze Incident**.

---

## Sample Incidents Included
- **INC-001:** Oracle Database Connection Failure (`ORA-12541: TNS:no listener`)
- **INC-002:** Linux Server Disk Space Full (`No space left on device`)
- **INC-003:** Application Returning HTTP 500 Error (Java / Apache Tomcat)
- **INC-004:** DNS Resolution Failure (`Temporary failure in name resolution`)
- **INC-005:** Java Application Out Of Memory Error (`Java heap space`)
