import { useEffect, useRef, useState } from "react";
import {
  AlertCircle,
  ChevronDown,
  FileText,
  Loader2,
  MoreHorizontal,
  Plus,
  Send,
  Sparkles,
  X,
} from "lucide-react";
import { motion } from "motion/react";
import { Link, useNavigate } from "react-router";
import axios from "axios";
import { Button, FileGlyph, PageHeading } from "../../components/Primitives";
import { MarkdownContent } from "./MarkdownContent";
import {
  askDocumentQuestion,
  listDocuments,
  type ChatCitation,
  type DocumentRecord,
} from "../../lib/api";

function labelStatus(status: DocumentRecord["processing_status"]): string {
  return status === "completed"
    ? "Ready"
    : status[0].toUpperCase() + status.slice(1);
}
function formatSize(bytes: number): string {
  return bytes < 1024 * 1024
    ? `${(bytes / 1024).toFixed(0)} KB`
    : `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}
function formatDate(value: string): string {
  return new Intl.DateTimeFormat(undefined, { dateStyle: "medium" }).format(
    new Date(value),
  );
}
function errorText(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;
    if (typeof detail === "string") return detail;
  }
  return "Your documents could not be loaded. Try again.";
}

interface ChatMessage {
  id: string;
  sender: "user" | "assistant";
  text: string;
  citations?: ChatCitation[];
  insufficientEvidence?: boolean;
  retrievalMethod?: string;
  modelName?: string;
  error?: boolean;
}

export function ChatPage() {
  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [selectedId, setSelectedId] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [menuOpen, setMenuOpen] = useState(false);
  const [detailsOpen, setDetailsOpen] = useState(false);
  const [question, setQuestion] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [chatError, setChatError] = useState("");
  const [activeCitation, setActiveCitation] = useState<ChatCitation | null>(null);

  // Document-specific message histories
  const [conversations, setConversations] = useState<Record<string, ChatMessage[]>>({});

  const menuRef = useRef<HTMLDivElement>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const navigate = useNavigate();
  const selected = documents.find((item) => item.id === selectedId) ?? null;

  const currentMessages = selectedId ? conversations[selectedId] || [] : [];

  const loadDocuments = async () => {
    setLoading(true);
    setError("");
    try {
      const items = await listDocuments();
      setDocuments(items);
      setSelectedId((current) => {
        if (current && items.some((item) => item.id === current)) return current;
        const newest = [...items].sort(
          (a, b) =>
            new Date(b.uploaded_at).getTime() -
            new Date(a.uploaded_at).getTime(),
        )[0];
        const newestReady = items
          .filter((item) => item.processing_status === "completed")
          .sort(
            (a, b) =>
              new Date(b.uploaded_at).getTime() -
              new Date(a.uploaded_at).getTime(),
          )[0];
        return (newestReady ?? newest)?.id ?? "";
      });
    } catch (reason) {
      setError(errorText(reason));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadDocuments();
  }, []);

  useEffect(() => {
    if (typeof messagesEndRef.current?.scrollIntoView === "function") {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [currentMessages, submitting]);

  useEffect(() => {
    if (!menuOpen) return;
    const outside = (event: MouseEvent) => {
      if (!menuRef.current?.contains(event.target as Node)) setMenuOpen(false);
    };
    const escape = (event: KeyboardEvent) => {
      if (event.key === "Escape") setMenuOpen(false);
    };
    document.addEventListener("mousedown", outside);
    document.addEventListener("keydown", escape);
    return () => {
      document.removeEventListener("mousedown", outside);
      document.removeEventListener("keydown", escape);
    };
  }, [menuOpen]);

  const clearConversation = () => {
    setQuestion("");
    setChatError("");
    setActiveCitation(null);
    if (selectedId) {
      setConversations((prev) => ({ ...prev, [selectedId]: [] }));
    }
  };

  const resetConversation = () => {
    clearConversation();
    setDetailsOpen(false);
  };

  const switchDocument = (id: string) => {
    if (id === selectedId) return;
    setSelectedId(id);
    setQuestion("");
    setChatError("");
    setActiveCitation(null);
    setDetailsOpen(false);
  };

  const submit = async () => {
    const trimmed = question.trim();
    if (!trimmed || submitting || !selectedId) return;

    setQuestion("");
    setChatError("");
    setSubmitting(true);

    const userMessage: ChatMessage = {
      id: `u-${Date.now()}`,
      sender: "user",
      text: trimmed,
    };

    setConversations((prev) => ({
      ...prev,
      [selectedId]: [...(prev[selectedId] || []), userMessage],
    }));

    try {
      const res = await askDocumentQuestion(selectedId, trimmed);
      const assistantMessage: ChatMessage = {
        id: `a-${Date.now()}`,
        sender: "assistant",
        text: res.answer,
        citations: res.citations,
        insufficientEvidence: res.insufficient_evidence,
        retrievalMethod: res.retrieval_method_used,
        modelName: res.model_name,
      };

      setConversations((prev) => ({
        ...prev,
        [selectedId]: [...(prev[selectedId] || []), assistantMessage],
      }));

      if (res.citations.length > 0) {
        setActiveCitation(res.citations[0]);
      }
    } catch (err: unknown) {
      let msg = "Failed to generate answer. Please try again.";
      if (axios.isAxiosError(err)) {
        if (err.response?.status === 429) {
          msg = "AI rate limit or quota exceeded. Please try again later.";
        } else if (err.response?.data?.detail) {
          msg = String(err.response.data.detail);
        } else if (err.message) {
          msg = err.message;
        }
      }
      setChatError(msg);
      const errMessage: ChatMessage = {
        id: `err-${Date.now()}`,
        sender: "assistant",
        text: msg,
        error: true,
      };
      setConversations((prev) => ({
        ...prev,
        [selectedId]: [...(prev[selectedId] || []), errMessage],
      }));
    } finally {
      setSubmitting(false);
    }
  };

  // Helper to render text with markdown and clickable citation badges
  const renderMessageContent = (
    text: string,
    citations?: ChatCitation[],
  ) => {
    return (
      <MarkdownContent
        content={text}
        citations={citations}
        activeCitation={activeCitation}
        onCitationClick={(cit) => setActiveCitation(cit)}
      />
    );
  };

  // Collect all citations in the conversation for the preview drawer
  const allConversationCitations = currentMessages
    .flatMap((m) => m.citations || [])
    .filter(
      (c, idx, arr) =>
        arr.findIndex((other) => other.chunk_id === c.chunk_id) === idx,
    );

  return (
    <div className="chat-page">
      <PageHeading
        eyebrow="Document intelligence"
        title="AI Chat"
        description="Ask a question. Get an answer you can trace back to the page."
        action={
          <Button variant="secondary" onClick={resetConversation}>
            <Plus size={16} /> New conversation
          </Button>
        }
      />
      <div className="chat-workspace">
        <section className="chat-main panel">
          <div className="chat-topline">
            <label className="chat-document-select">
              {selected && <FileGlyph type={selected.file_extension} />}
              <span className="chat-document-select-copy">
                {loading ? (
                  <strong role="status">Loading your documents…</strong>
                ) : error ? (
                  <strong>Documents unavailable</strong>
                ) : selected ? (
                  <>
                    <strong>{selected.original_filename}</strong>
                    <small>{labelStatus(selected.processing_status)}</small>
                  </>
                ) : (
                  <strong>No documents in your library</strong>
                )}
              </span>
              <select
                aria-label="Select chat document"
                value={selectedId}
                onChange={(event) => switchDocument(event.target.value)}
                disabled={loading || Boolean(error) || !documents.length}
              >
                <option value="">
                  {documents.length ? "Select a document" : "No documents"}
                </option>
                {documents.map((document) => (
                  <option key={document.id} value={document.id}>
                    {document.original_filename} ·{" "}
                    {labelStatus(document.processing_status)}
                  </option>
                ))}
              </select>
              <ChevronDown size={16} />
            </label>
            <div className="chat-menu-anchor" ref={menuRef}>
              <button
                className="icon-button"
                aria-label="Conversation options"
                aria-haspopup="menu"
                aria-expanded={menuOpen}
                disabled={!selected}
                onClick={() => setMenuOpen((open) => !open)}
              >
                <MoreHorizontal size={18} />
              </button>
              {menuOpen && selected && (
                <div className="chat-menu" role="menu">
                  <button
                    role="menuitem"
                    onClick={() => {
                      setMenuOpen(false);
                      setDetailsOpen(true);
                    }}
                  >
                    View document details
                  </button>
                  <button
                    role="menuitem"
                    onClick={() => {
                      setMenuOpen(false);
                      navigate("/app/documents", {
                        state: { openDocumentId: selected.id },
                      });
                    }}
                  >
                    View extracted text
                  </button>
                  <button
                    role="menuitem"
                    onClick={() => {
                      setMenuOpen(false);
                      setSelectedId("");
                      clearConversation();
                    }}
                  >
                    Remove from chat
                  </button>
                </div>
              )}
            </div>
          </div>
          {error && (
            <div className="preview-notice preview-notice--error" role="alert" style={{ margin: "1rem" }}>
              <AlertCircle size={16} />
              <span>{error}</span>
            </div>
          )}
          {!loading && !error && !documents.length && (
            <div className="chat-no-doc-empty">
              <p>Upload a document to start a document chat.</p>
              <Link to="/app/documents">Go to My Documents</Link>
            </div>
          )}
          <div className="chat-messages">
            {currentMessages.length === 0 && (
              <div className="chat-empty-state" role="status">
                <Sparkles size={20} />
                <strong>
                  {selected
                    ? "Start a new conversation"
                    : "Choose a document to begin"}
                </strong>
                <p>
                  Type a question below. Answers will be grounded in the
                  selected document with citations.
                </p>
              </div>
            )}
            {currentMessages.map((msg) => (
              <div
                key={msg.id}
                className={`message message--${msg.sender} ${
                  msg.error ? "message--error" : ""
                }`}
              >
                <span className="avatar avatar--small">
                  {msg.sender === "user" ? "You" : msg.modelName === "mock" ? "Mock" : "AI"}
                </span>
                <div>
                  {renderMessageContent(msg.text, msg.citations)}
                  {msg.insufficientEvidence && (
                    <div className="insufficient-evidence-badge">
                      <AlertCircle size={14} />
                      <span>Insufficient document evidence for a complete answer</span>
                    </div>
                  )}
                  {msg.retrievalMethod && (
                    <small className="chat-meta">
                      Method: {msg.retrievalMethod}
                      {msg.modelName && (
                        <>
                          {" · "}
                          {msg.modelName === "mock" ? (
                            <span className="chat-meta-model chat-meta-model--mock" style={{ color: "#b45309", fontWeight: 600 }}>
                              Mock (Offline Test)
                            </span>
                          ) : (
                            <span className="chat-meta-model chat-meta-model--ai" style={{ color: "#15803d", fontWeight: 600 }}>
                              AI ({msg.modelName})
                            </span>
                          )}
                        </>
                      )}
                    </small>
                  )}
                </div>
              </div>
            ))}
            {submitting && (
              <div className="message message--assistant message--loading" role="status">
                <span className="avatar avatar--small">AI</span>
                <div className="chat-thinking">
                  <Loader2 size={16} className="animate-spin" />
                  <span>Searching document and generating grounded answer…</span>
                </div>
              </div>
            )}
            {chatError && (
              <div className="preview-notice preview-notice--error" role="alert">
                <AlertCircle size={16} />
                <span>{chatError}</span>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
          <div className="chat-compose">
            <div className="suggestions-label">TRY ASKING</div>
            <div className="question-suggestions">
              <button
                type="button"
                onClick={() => setQuestion("Summarize this document")}
                disabled={submitting || !selected}
              >
                Summarize this document
              </button>
              <button
                type="button"
                onClick={() => setQuestion("Explain the key points")}
                disabled={submitting || !selected}
              >
                Explain the key points
              </button>
              <button
                type="button"
                onClick={() => setQuestion("What should I know?")}
                disabled={submitting || !selected}
              >
                What should I know?
              </button>
            </div>
            <div className="compose-box">
              <textarea
                aria-label="Ask a question about your document"
                placeholder={
                  selected
                    ? "Ask anything about this document..."
                    : "Select a document to ask questions..."
                }
                rows={2}
                value={question}
                disabled={submitting || !selected}
                onChange={(event) => setQuestion(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter" && !event.shiftKey) {
                    event.preventDefault();
                    submit();
                  }
                }}
              />
              <div className="compose-tools">
                <span>Answers are verified against cited sources</span>
                <button
                  className="send-button"
                  aria-label="Send question"
                  disabled={submitting || !question.trim() || !selected}
                  onClick={submit}
                >
                  {submitting ? <Loader2 size={16} className="animate-spin" /> : <Send size={16} />}
                </button>
              </div>
            </div>
            <p className="chat-disclaimer">
              AI can make mistakes. Check important details in the cited source.
            </p>
          </div>
        </section>
        <motion.aside
          className="source-panel"
          initial={false}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.2 }}
        >
          <div className="source-head">
            <div>
              <p className="page-eyebrow">SOURCE PREVIEW</p>
              <h3>Your sources</h3>
            </div>
            {activeCitation && (
              <button
                className="icon-button"
                aria-label="Close source preview"
                onClick={() => setActiveCitation(null)}
              >
                <X size={16} />
              </button>
            )}
          </div>

          {activeCitation ? (
            <div className="source-detail-card" role="region" aria-label="Citation details">
              <div className="source-detail-header">
                <span className="source-tag">Citation [{activeCitation.citation_id}]</span>
                <span className="source-page">
                  {activeCitation.page_number
                    ? `Page ${activeCitation.page_number}`
                    : `Section ${activeCitation.source_index}`}
                </span>
              </div>
              <blockquote className="source-quote">
                “{activeCitation.quote}”
              </blockquote>
              <div className="source-meta">
                <small>Kind: {activeCitation.source_kind}</small>
                <small>Chunk ID: {activeCitation.chunk_id.slice(0, 12)}…</small>
              </div>
            </div>
          ) : allConversationCitations.length > 0 ? (
            <div className="source-list">
              <p className="source-subtitle">
                Click any citation tag [1] or select a passage below:
              </p>
              {allConversationCitations.map((c) => (
                <button
                  key={c.chunk_id}
                  type="button"
                  className="source-snippet-card"
                  onClick={() => setActiveCitation(c)}
                >
                  <div className="source-snippet-top">
                    <strong>[{c.citation_id}]</strong>
                    <span>{c.page_number ? `Page ${c.page_number}` : `Item ${c.source_index}`}</span>
                  </div>
                  <p className="source-snippet-text">{c.quote.slice(0, 100)}…</p>
                </button>
              ))}
            </div>
          ) : (
            <div className="source-empty">
              <div className="source-empty-art">
                <FileText size={28} />
              </div>
              <h4>No citations yet</h4>
              <p>
                When you ask a question, supporting citations and source
                passages will appear here.
              </p>
            </div>
          )}
        </motion.aside>
      </div>
      {detailsOpen && selected && (
        <div
          className="modal-backdrop"
          role="presentation"
          onMouseDown={() => setDetailsOpen(false)}
        >
          <section
            className="modal-card"
            role="dialog"
            aria-modal="true"
            aria-labelledby="chat-document-details-title"
            onMouseDown={(event) => event.stopPropagation()}
          >
            <button
              className="modal-close icon-button"
              aria-label="Close document details"
              onClick={() => setDetailsOpen(false)}
            >
              ×
            </button>
            <p className="page-eyebrow">Document details</p>
            <h2 id="chat-document-details-title">
              {selected.original_filename}
            </h2>
            <div className="modal-form">
              <label>
                File size
                <input readOnly value={formatSize(selected.file_size_bytes)} />
              </label>
              <label>
                Type
                <input readOnly value={selected.file_extension.toUpperCase()} />
              </label>
              <label>
                Status
                <input
                  readOnly
                  value={labelStatus(selected.processing_status)}
                />
              </label>
              <label>
                Uploaded
                <input readOnly value={formatDate(selected.uploaded_at)} />
              </label>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
