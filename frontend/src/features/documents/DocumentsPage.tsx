import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import axios from "axios";
import {
  AlertCircle,
  Check,
  FileText,
  LoaderCircle,
  RefreshCw,
  Search,
  Sparkles,
  Trash2,
  Upload,
  X,
} from "lucide-react";
import { motion } from "motion/react";
import { useLocation, useNavigate } from "react-router";
import {
  Button,
  EmptyState,
  FileGlyph,
  PageHeading,
} from "../../components/Primitives";
import {
  deleteDocument,
  getDocumentContent,
  listDocuments,
  uploadDocument,
  type DocumentContent,
  type DocumentRecord,
  type ProcessingStatus,
} from "../../lib/api";
import { DocumentIntelligenceModal } from "./DocumentIntelligenceModal";

const filters = ["All files", "PDF", "DOCX", "TXT"];

function apiError(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;
    if (typeof detail === "string") return detail;
  }
  return "We couldn’t complete that request. Check your connection and try again.";
}

function statusLabel(status: ProcessingStatus): string {
  return status === "completed"
    ? "Ready"
    : status[0].toUpperCase() + status.slice(1);
}

function formatDate(value: string): string {
  return new Intl.DateTimeFormat(undefined, {
    month: "short",
    day: "numeric",
    year: "numeric",
  }).format(new Date(value));
}

function formatSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(0)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function sourceLabel(
  kind: string,
  index: number,
  pageNumber: number | null,
): string {
  if (pageNumber !== null) return `Page ${pageNumber}`;
  if (kind === "txt_line") return `Line ${index}`;
  if (kind === "docx_table_row") return `Table row ${index}`;
  return `Paragraph ${index}`;
}

export function DocumentsPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [filter, setFilter] = useState("All files");
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [listError, setListError] = useState("");
  const [pageMessage, setPageMessage] = useState("");
  const [isDragging, setIsDragging] = useState(false);
  const [uploadingName, setUploadingName] = useState("");
  const [uploadProgress, setUploadProgress] = useState<number | null>(null);
  const [pendingDelete, setPendingDelete] = useState<DocumentRecord | null>(
    null,
  );
  const [deleting, setDeleting] = useState(false);
  const [activeDocument, setActiveDocument] = useState<DocumentRecord | null>(
    null,
  );
  const [intelDocument, setIntelDocument] = useState<DocumentRecord | null>(
    null,
  );
  const [content, setContent] = useState<DocumentContent | null>(null);
  const [contentLoading, setContentLoading] = useState(false);
  const [contentError, setContentError] = useState("");
  const fileInput = useRef<HTMLInputElement>(null);

  const loadDocuments = useCallback(async (showLoading = true) => {
    if (showLoading) setLoading(true);
    setListError("");
    try {
      setDocuments(await listDocuments());
    } catch (error) {
      setListError(apiError(error));
    } finally {
      if (showLoading) setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadDocuments();
  }, [loadDocuments]);

  useEffect(() => {
    if (
      !documents.some((document) =>
        ["uploaded", "processing"].includes(document.processing_status),
      )
    ) {
      return;
    }
    const timer = window.setTimeout(() => void loadDocuments(false), 1500);
    return () => window.clearTimeout(timer);
  }, [documents, loadDocuments]);

  const visible = useMemo(
    () =>
      documents.filter(
        (document) =>
          (filter === "All files" ||
            document.file_extension.toUpperCase() === filter) &&
          document.original_filename
            .toLowerCase()
            .includes(query.toLowerCase()),
      ),
    [documents, filter, query],
  );

  const submitFile = useCallback(
    async (file: File) => {
      setPageMessage("");
      setListError("");
      setUploadingName(file.name);
      setUploadProgress(null);
      try {
        const uploaded = await uploadDocument(file, setUploadProgress);
        setDocuments((current) => [
          uploaded,
          ...current.filter((item) => item.id !== uploaded.id),
        ]);
        setPageMessage(
          `${file.name} was uploaded. Text extraction has started.`,
        );
        await loadDocuments(false);
      } catch (error) {
        setPageMessage(apiError(error));
      } finally {
        setUploadingName("");
        setUploadProgress(null);
        if (fileInput.current) fileInput.current.value = "";
      }
    },
    [loadDocuments],
  );

  const openContent = async (document: DocumentRecord) => {
    setActiveDocument(document);
    setContent(null);
    setContentError("");
    setContentLoading(true);
    try {
      setContent(await getDocumentContent(document.id));
    } catch (error) {
      setContentError(apiError(error));
    } finally {
      setContentLoading(false);
    }
  };

  useEffect(() => {
    const openDocumentId = (
      location.state as { openDocumentId?: string } | null
    )?.openDocumentId;
    if (!openDocumentId || loading) return;
    const target = documents.find((document) => document.id === openDocumentId);
    if (target) void openContent(target);
    navigate(location.pathname, { replace: true, state: null });
  }, [documents, loading, location.pathname, location.state, navigate]);

  const confirmDelete = async () => {
    if (!pendingDelete) return;
    setDeleting(true);
    setPageMessage("");
    try {
      await deleteDocument(pendingDelete.id);
      setDocuments((current) =>
        current.filter((item) => item.id !== pendingDelete.id),
      );
      setPageMessage(`${pendingDelete.original_filename} was deleted.`);
      setPendingDelete(null);
      if (activeDocument?.id === pendingDelete.id) setActiveDocument(null);
    } catch (error) {
      setPageMessage(apiError(error));
    } finally {
      setDeleting(false);
    }
  };

  return (
    <div className="document-page">
      <PageHeading
        eyebrow="Your library"
        title="My Documents"
        description="Upload a file to privately extract its text and preserve its source order."
        action={
          <Button onClick={() => fileInput.current?.click()}>
            <Upload size={16} /> Add document
          </Button>
        }
      />

      <input
        ref={fileInput}
        className="document-file-input"
        type="file"
        accept=".pdf,.docx,.txt,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document,text/plain"
        aria-label="Choose a PDF, DOCX or TXT document"
        disabled={Boolean(uploadingName)}
        onChange={(event) => {
          const file = event.currentTarget.files?.[0];
          if (file) void submitFile(file);
        }}
      />

      <section
        className={`document-dropzone${isDragging ? " is-dragging" : ""}${uploadingName ? " is-uploading" : ""}`}
        onDragEnter={(event) => {
          event.preventDefault();
          setIsDragging(true);
        }}
        onDragOver={(event) => event.preventDefault()}
        onDragLeave={(event) => {
          if (
            !event.currentTarget.contains(event.relatedTarget as Node | null)
          ) {
            setIsDragging(false);
          }
        }}
        onDrop={(event) => {
          event.preventDefault();
          setIsDragging(false);
          const file = event.dataTransfer.files[0];
          if (file && !uploadingName) void submitFile(file);
        }}
      >
        <div className="document-dropzone-icon">
          <Upload size={19} />
        </div>
        <div className="document-dropzone-copy">
          <strong>
            {uploadingName
              ? `Uploading ${uploadingName}`
              : "Drop a document here"}
          </strong>
          <span>PDF, DOCX or TXT · maximum 25 MB</span>
          {uploadingName && uploadProgress !== null && (
            <div
              className="document-upload-progress"
              role="progressbar"
              aria-valuenow={uploadProgress}
              aria-valuemin={0}
              aria-valuemax={100}
            >
              <span style={{ width: `${uploadProgress}%` }} />
              <small>{uploadProgress}% uploaded</small>
            </div>
          )}
        </div>
        <Button variant="secondary" onClick={() => fileInput.current?.click()}>
          Browse files
        </Button>
      </section>

      {pageMessage && (
        <p className="document-page-message" role="status">
          {pageMessage}
        </p>
      )}
      {listError && (
        <div className="document-alert" role="alert">
          <AlertCircle size={17} />
          <span>{listError}</span>
          <Button variant="secondary" onClick={() => void loadDocuments()}>
            Retry
          </Button>
        </div>
      )}

      <div className="library-toolbar">
        <label className="field-search">
          <Search size={16} />
          <input
            aria-label="Search documents"
            placeholder="Find a document..."
            value={query}
            onChange={(event) => setQuery(event.target.value)}
          />
        </label>
        <div
          className="filter-tabs"
          role="tablist"
          aria-label="Filter by file type"
        >
          {filters.map((item) => (
            <button
              key={item}
              role="tab"
              aria-selected={filter === item}
              className={
                filter === item ? "filter-tab is-selected" : "filter-tab"
              }
              onClick={() => setFilter(item)}
            >
              {item}
            </button>
          ))}
        </div>
      </div>

      <div className="library-summary">
        <span>
          <strong>{visible.length}</strong> documents <i>·</i> sorted by
          recently added
        </span>
        <button
          className="document-refresh"
          onClick={() => void loadDocuments()}
          disabled={loading}
        >
          <RefreshCw size={14} className={loading ? "is-spinning" : ""} />{" "}
          Refresh
        </button>
      </div>

      <section className="panel library-panel" aria-label="Your documents">
        <div className="table-head">
          <span>DOCUMENT</span>
          <span>DATE ADDED</span>
          <span>STATUS</span>
          <span />
        </div>
        {loading ? (
          <div className="document-list-state" role="status">
            <LoaderCircle className="is-spinning" size={20} /> Loading your
            documents…
          </div>
        ) : !listError && visible.length === 0 ? (
          <EmptyState
            icon={FileText}
            title={
              query || filter !== "All files"
                ? "No documents found"
                : "Your library is ready"
            }
            description={
              query || filter !== "All files"
                ? "Try another search or file type."
                : "Add a PDF, DOCX or TXT file to start extracting searchable text."
            }
            action={
              query || filter !== "All files" ? undefined : (
                <Button onClick={() => fileInput.current?.click()}>
                  Add your first document
                </Button>
              )
            }
          />
        ) : (
          <div className="document-list">
            {visible.map((document) => (
              <motion.article
                layout
                key={document.id}
                className="document-row document-row--real"
              >
                <FileGlyph type={document.file_extension} />
                <div className="document-main">
                  <strong title={document.original_filename}>
                    {document.original_filename}
                  </strong>
                  <small>
                    {document.file_extension.toUpperCase()} <span>·</span>{" "}
                    {formatSize(document.file_size_bytes)} <span>·</span>{" "}
                    {document.segment_count} text segments
                  </small>
                  {document.processing_status === "failed" &&
                    document.processing_error && (
                      <small className="document-row-error">
                        {document.processing_error}
                      </small>
                    )}
                </div>
                <span className="document-date">
                  {formatDate(document.uploaded_at)}
                </span>
                <span
                  className={`status-chip status-chip--${document.processing_status}`}
                >
                  {document.processing_status === "completed" ? (
                    <Check size={12} />
                  ) : (
                    <i />
                  )}
                  {statusLabel(document.processing_status)}
                </span>
                <div className="document-row-actions">
                  <button
                    className="document-action"
                    onClick={() => setIntelDocument(document)}
                    aria-label={`View intelligence and deadlines for ${document.original_filename}`}
                    style={{ display: "inline-flex", alignItems: "center", gap: 4 }}
                  >
                    <Sparkles size={13} /> Intelligence
                  </button>
                  <button
                    className="document-action"
                    onClick={() => void openContent(document)}
                    aria-label={`View extracted text for ${document.original_filename}`}
                  >
                    View text
                  </button>
                  <button
                    className="document-action document-action--delete"
                    onClick={() => setPendingDelete(document)}
                    aria-label={`Delete ${document.original_filename}`}
                  >
                    <Trash2 size={15} />
                  </button>
                </div>
              </motion.article>
            ))}
          </div>
        )}
      </section>

      {activeDocument && (
        <div
          className="modal-backdrop"
          role="presentation"
          onMouseDown={() => setActiveDocument(null)}
        >
          <section
            className="modal-card document-content-modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="document-content-title"
            onMouseDown={(event) => event.stopPropagation()}
          >
            <button
              className="modal-close icon-button"
              onClick={() => setActiveDocument(null)}
              aria-label="Close extracted text"
            >
              <X size={18} />
            </button>
            <p className="page-eyebrow">Extracted content</p>
            <h2 id="document-content-title">
              {activeDocument.original_filename}
            </h2>
            {contentLoading ? (
              <p role="status">Loading extracted text…</p>
            ) : contentError ? (
              <div className="document-alert" role="alert">
                {contentError}
              </div>
            ) : content?.processing_status === "failed" ? (
              <div className="document-alert" role="alert">
                {content.processing_error}
              </div>
            ) : content?.segments.length ? (
              <div className="document-content-segments">
                {content.segments.map((segment) => (
                  <article key={segment.ordinal}>
                    <small>
                      {sourceLabel(
                        segment.source_kind,
                        segment.source_index,
                        segment.page_number,
                      )}
                    </small>
                    <p>{segment.text}</p>
                  </article>
                ))}
              </div>
            ) : (
              <p role="status">
                Text extraction is still in progress. Refresh the library in a
                moment.
              </p>
            )}
          </section>
        </div>
      )}

      {intelDocument && (
        <DocumentIntelligenceModal
          document={intelDocument}
          onClose={() => setIntelDocument(null)}
          onOpenReminders={() => navigate("/app/reminders")}
        />
      )}

      {pendingDelete && (
        <div
          className="modal-backdrop"
          role="presentation"
          onMouseDown={() => !deleting && setPendingDelete(null)}
        >
          <section
            className="modal-card document-delete-modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="document-delete-title"
            onMouseDown={(event) => event.stopPropagation()}
          >
            <button
              className="modal-close icon-button"
              onClick={() => setPendingDelete(null)}
              aria-label="Close delete confirmation"
              disabled={deleting}
            >
              <X size={18} />
            </button>
            <div className="empty-icon">
              <Trash2 size={21} />
            </div>
            <p className="page-eyebrow">Delete document</p>
            <h2 id="document-delete-title">Remove this file?</h2>
            <p>
              <strong>{pendingDelete.original_filename}</strong> and its
              extracted text will be permanently removed from your library.
            </p>
            <div className="document-delete-actions">
              <Button
                variant="secondary"
                onClick={() => setPendingDelete(null)}
                disabled={deleting}
              >
                Cancel
              </Button>
              <Button onClick={() => void confirmDelete()} disabled={deleting}>
                {deleting ? "Deleting…" : "Delete document"}
              </Button>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
