import { useEffect, useState } from "react";
import "./App.css";

const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const SAMPLE_INCIDENTS = [
  { label: "Oracle ORA-12541", text: "My Oracle database connection is failing" },
  { label: "Linux Disk Full", text: "My Linux server says No space left on device" },
  { label: "HTTP 500 Tomcat", text: "My Tomcat application is returning HTTP 500 error" },
  { label: "DNS Failure", text: "Temporary failure in name resolution DNS error" },
  { label: "Java OOM Error", text: "Java application crashing with OutOfMemoryError heap space" },
];

function escapeHtml(str) {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function formatInline(str) {
  return escapeHtml(str)
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/`([^`]+)`/g, "<code>$1</code>");
}

function renderMarkdown(md) {
  const lines = (md || "").split("\n");
  let html = "";
  let listType = null;

  const closeList = () => {
    if (listType) {
      html += `</${listType}>`;
      listType = null;
    }
  };

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) {
      closeList();
      continue;
    }
    if (/^---+$/.test(line)) {
      closeList();
      html += "<hr />";
    } else if (line.startsWith("### ")) {
      closeList();
      html += `<h3>${formatInline(line.slice(4))}</h3>`;
    } else if (/^[-*]\s+/.test(line)) {
      if (listType !== "ul") {
        closeList();
        html += "<ul>";
        listType = "ul";
      }
      html += `<li>${formatInline(line.replace(/^[-*]\s+/, ""))}</li>`;
    } else if (/^\d+\.\s+/.test(line)) {
      if (listType !== "ol") {
        closeList();
        html += "<ol>";
        listType = "ol";
      }
      html += `<li>${formatInline(line.replace(/^\d+\.\s+/, ""))}</li>`;
    } else {
      closeList();
      html += `<p>${formatInline(line)}</p>`;
    }
  }
  closeList();
  return html;
}

export default function App() {
  const [question, setQuestion] = useState("");
  const [apiStatus, setApiStatus] = useState("checking"); // checking | online | offline
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    const checkHealth = async () => {
      try {
        const res = await fetch(`${API_BASE}/health`);
        setApiStatus(res.ok ? "online" : "offline");
      } catch {
        setApiStatus("offline");
      }
    };
    checkHealth();
  }, []);

  const analyzeIncident = async (overrideQuestion) => {
    const q = (overrideQuestion ?? question).trim();
    setError("");
    setResult(null);

    if (!q) {
      setError("Please describe an incident before submitting.");
      return;
    }

    if (overrideQuestion) setQuestion(overrideQuestion);
    setLoading(true);

    try {
      const res = await fetch(`${API_BASE}/api/troubleshoot`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Request failed.");

      setResult(data);
      setHistory((prev) =>
        prev[0] === q ? prev : [q, ...prev.filter((item) => item !== q)].slice(0, 5)
      );
    } catch (err) {
      setError(`Error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = async () => {
    if (!result?.answer) return;
    await navigator.clipboard.writeText(result.answer);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };

  const handleKeyDown = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      analyzeIncident();
    }
  };

  const sourceFiles = (result?.sources || []).map((s) => s.split(/[/\\]/).pop());

  return (
    <div className="page">
      <header className="topbar">
        <div className="topbar-inner">
          <div className="brand">
            <div className="logo">IQ</div>
            <div>
              <div className="brand-title">IncidentIQ</div>
              <div className="brand-sub">RAG &amp; LangGraph Troubleshooting Copilot</div>
            </div>
          </div>
          <div className={`status-pill ${apiStatus}`}>
            <span className="status-dot" />
            <span>
              {apiStatus === "online"
                ? "API Online"
                : apiStatus === "offline"
                ? "API Offline"
                : "Checking API..."}
            </span>
          </div>
        </div>
      </header>

      <main className="layout">
        <section>
          <div className="card composer">
            <h1 className="hero-heading">Diagnose an incident</h1>
            <p className="hero-desc">
              Describe an error or outage below. IncidentIQ retrieves matching historical
              runbooks, synthesizes a root-cause analysis, and validates the response against
              retrieved evidence.
            </p>

            <textarea
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Example: My Oracle database connection is failing with ORA-12541..."
            />

            <div className="chips-label">Try a sample incident</div>
            <div className="chips">
              {SAMPLE_INCIDENTS.map((item) => (
                <button
                  key={item.label}
                  className="chip"
                  onClick={() => setQuestion(item.text)}
                >
                  {item.label}
                </button>
              ))}
            </div>

            <div className="actions">
              <span className="hint">
                Press <kbd>Ctrl</kbd> + <kbd>Enter</kbd> to submit
              </span>
              <button
                className="btn-primary"
                disabled={loading}
                onClick={() => analyzeIncident()}
              >
                {loading ? "Analyzing..." : "Analyze Incident"}
              </button>
            </div>

            {error && <div className="error-box">{error}</div>}
          </div>

          {loading && (
            <div className="card loading-card">
              <div className="loader-row">
                <div className="spinner" />
                <span>Running Retrieve → Generate → Validate workflow...</span>
              </div>
              <div className="skeleton" style={{ width: "70%" }} />
              <div className="skeleton" style={{ width: "95%" }} />
              <div className="skeleton" style={{ width: "85%" }} />
              <div className="skeleton" style={{ width: "55%" }} />
            </div>
          )}

          {result && !loading && (
            <div className="card result-card">
              <div className="result-header">
                <div className="badges">
                  <span
                    className={`badge ${
                      result.is_supported ? "badge-verified" : "badge-unverified"
                    }`}
                  >
                    {result.is_supported ? "✓ Evidence Verified" : "⚠ Unverified Answer"}
                  </span>
                  <span className="badge badge-neutral">Retry: {result.retry_count}</span>
                </div>
                <button className="btn-secondary" onClick={handleCopy}>
                  {copied ? "Copied!" : "Copy Answer"}
                </button>
              </div>

              <div
                className="result-body"
                dangerouslySetInnerHTML={{ __html: renderMarkdown(result.answer) }}
              />

              <div className="result-footer">
                <span>Sources:</span>
                {sourceFiles.length ? (
                  sourceFiles.map((name) => (
                    <span key={name} className="source-tag">
                      {name}
                    </span>
                  ))
                ) : (
                  <span>None matched</span>
                )}
              </div>
            </div>
          )}
        </section>

        <aside className="sidebar">
          <div className="card side-card">
            <h2 className="side-title">LangGraph Pipeline</h2>
            <div className="flow">
              <div className="flow-step">
                <span className="step-num">1</span>Retrieve from ChromaDB
              </div>
              <div className="flow-step">
                <span className="step-num">2</span>Generate with Gemini
              </div>
              <div className="flow-step">
                <span className="step-num">3</span>Validate Evidence
              </div>
            </div>
          </div>

          <div className="card side-card">
            <h2 className="side-title">Recent Queries</h2>
            <div className="history-list">
              {history.length === 0 ? (
                <p className="empty-history">Your analyzed incidents will appear here.</p>
              ) : (
                history.map((item) => (
                  <button
                    key={item}
                    className="history-item"
                    onClick={() => analyzeIncident(item)}
                  >
                    {item.length > 65 ? item.slice(0, 65) + "…" : item}
                  </button>
                ))
              )}
            </div>
          </div>
        </aside>
      </main>
    </div>
  );
}