# IncidentIQ — AI Incident Management & Troubleshooting Copilot

**IncidentIQ** is a full-stack AI troubleshooting assistant built with **RAG (Retrieval-Augmented Generation)** and **LangGraph**. Engineers can describe a technical incident in a clean **React + Vite** web interface, and the backend retrieves matching historical runbooks, generates a root-cause analysis with step-by-step remediation instructions, validates the response against retrieved evidence, and cites the exact source files used.

---

## How I Built It (Architecture & Tech Stack)

The project uses a decoupled **FastAPI backend** and a **React + Vite frontend**:

- **Document Ingestion:** Loads structured incident runbooks (`Backend/data/incidents/INC1.md` – `INC5.md`) with LangChain's `DirectoryLoader` and splits them into overlapping chunks (`chunk_size=500`, `chunk_overlap=100`).
- **Vector Retrieval:** Embeds document chunks using **`gemini-embedding-001`** and stores them in a persistent **ChromaDB** collection (`incident_knowledge`). Queries run with a similarity score threshold (`k=3`, `score_threshold=0.45`).
- **Stateful LangGraph Workflow:** Orchestrates a three-node pipeline in `Backend/app/workflow/graph.py`:
  1. **`retrieve`** — Fetches the most relevant historical incident chunks from ChromaDB.
  2. **`generate`** — Sends the query and retrieved context to **`gemini-3.5-flash-lite`** with strict grounding prompts and retry/backoff handling.
  3. **`validate`** — Fact-checks the generated answer against the retrieved evidence (`YES`/`NO`). If unsupported, a conditional edge retries retrieval (up to the configured limit) before returning.
- **API Layer:** Built with **FastAPI** (`Backend/main.py`) exposing `GET /health` and `POST /api/troubleshoot` with Pydantic validation and CORS enabled for the React client.
- **Frontend UI:** Built with **React + Vite** (`Frontend/`) featuring a live API health indicator, one-click sample incident chips, Markdown rendering, copy-to-clipboard, evidence verification badges, source citation tags, and recent query history.

### Tech Stack
- **Frontend:** React, Vite, HTML5, CSS3, JavaScript
- **Backend:** Python, FastAPI, Uvicorn, Pydantic
- **AI / RAG:** LangChain, LangGraph, Google Gemini (`gemini-3.5-flash-lite`, `gemini-embedding-001`), ChromaDB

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
│   ├── data/incidents/      # Historical incident runbooks (INC1–INC5)
│   ├── main.py              # FastAPI server & API endpoints
│   └── requirements.txt     # Python dependencies
├── Frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React UI & API integration
│   │   ├── App.css          # Application styling
│   │   ├── index.css        # Base stylesheet
│   │   └── main.jsx         # React entry point
│   ├── index.html           # HTML template
│   ├── package.json         # Node dependencies & scripts
│   └── vite.config.js       # Vite configuration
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

Install Python dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configure Backend environment variables
Create a `.env` file inside `Backend/`:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Start the FastAPI server
```bash
uvicorn main:app --reload
```
- API root: `http://127.0.0.1:8000`
- Health check: `http://127.0.0.1:8000/health`
- Interactive Swagger docs: `http://127.0.0.1:8000/docs`

### 5. Set up and run the React Frontend
Open a **second terminal** from the repository root:
```bash
cd Frontend
npm install
```

Create a `.env` file inside `Frontend/`:
```env
VITE_API_URL=[http://127.0.0.1:8000](http://127.0.0.1:8000)
```

Start the Vite dev server:
```bash
npm run dev
```

Open **`http://localhost:5173`** in your browser. Once the top-right status pill reads **API Online**, click any sample incident chip or describe your own issue and click **Analyze Incident**.

---

## Sample Incidents Included
- **INC-001:** Oracle Database Connection Failure (`ORA-12541: TNS:no listener`)
- **INC-002:** Linux Server Disk Space Full (`No space left on device`)
- **INC-003:** Application Returning HTTP 500 Error (Java / Apache Tomcat)
- **INC-004:** DNS Resolution Failure (`Temporary failure in name resolution`)
- **INC-005:** Java Application Out Of Memory Error (`Java heap space`)
