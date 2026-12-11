import { useCallback, useEffect, useMemo, useState } from "react";
import {
  AlertCircle,
  ArrowRight,
  ArrowUpRight,
  CalendarDays,
  Clock3,
  FilePlus2,
  FileText,
  LoaderCircle,
  MessageSquareText,
  Plus,
  RefreshCw,
  Upload,
  WandSparkles,
} from "lucide-react";
import { motion } from "motion/react";
import { Link, useNavigate } from "react-router";
import {
  Button,
  DocumentRow,
  PageHeading,
  SectionTitle,
  type DocumentRowItem,
} from "../../components/Primitives";
import { useAuth } from "../../auth/useAuth";
import {
  listActivity,
  listDocuments,
  listReminders,
  type ActivityEvent,
  type DocumentRecord,
  type ProcessingStatus,
  type ScheduledReminderRecord,
} from "../../lib/api";
import { getLocalGreeting, groupUpcomingDeadlines } from "../../lib/reminders";

function statusLabel(
  status: ProcessingStatus,
): "Ready" | "Processing" | "Uploaded" | "Failed" {
  if (status === "completed") return "Ready";
  if (status === "processing") return "Processing";
  if (status === "failed") return "Failed";
  return "Uploaded";
}

function formatSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${Math.max(1, Math.round(bytes / 1024))} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function formatUploadDateTime(value: string): string {
  return new Intl.DateTimeFormat(undefined, {
    month: "short",
    day: "numeric",
    year: "numeric",
    hour: "numeric",
    minute: "2-digit",
  }).format(new Date(value));
}

function activityDotKind(eventType: ActivityEvent["event_type"]): string {
  if (eventType === "document_processing_completed") return "processed";
  if (eventType === "document_processing_failed") return "reminder";
  if (eventType === "document_deleted") return "chat";
  return "document";
}

export function OverviewPage() {
  const { user } = useAuth();
  const navigate = useNavigate();

  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [docsLoading, setDocsLoading] = useState(true);
  const [docsError, setDocsError] = useState("");

  const [reminders, setReminders] = useState<ScheduledReminderRecord[]>([]);
  const [remindersLoading, setRemindersLoading] = useState(true);
  const [remindersError, setRemindersError] = useState("");

  const [activities, setActivities] = useState<ActivityEvent[]>([]);
  const [activityLoading, setActivityLoading] = useState(true);
  const [activityError, setActivityError] = useState("");

  const loadDocuments = useCallback(async (showLoading = true) => {
    if (showLoading) setDocsLoading(true);
    setDocsError("");
    try {
      const list = await listDocuments();
      setDocuments(list);
    } catch {
      setDocsError("Could not load your recent documents.");
    } finally {
      if (showLoading) setDocsLoading(false);
    }
  }, []);

  const loadReminders = useCallback(async (showLoading = true) => {
    if (showLoading) setRemindersLoading(true);
    setRemindersError("");
    try {
      const res = await listReminders();
      setReminders(res.items);
    } catch {
      setRemindersError("Could not load upcoming deadlines.");
    } finally {
      if (showLoading) setRemindersLoading(false);
    }
  }, []);

  const loadActivities = useCallback(async (showLoading = true) => {
    if (showLoading) setActivityLoading(true);
    setActivityError("");
    try {
      const page = await listActivity({ limit: 3, offset: 0 });
      setActivities(page.items);
    } catch {
      setActivityError("Could not load recent activity.");
    } finally {
      if (showLoading) setActivityLoading(false);
    }
  }, []);

  const loadAll = useCallback(
    (showLoading = true) => {
      void loadDocuments(showLoading);
      void loadReminders(showLoading);
      void loadActivities(showLoading);
    },
    [loadDocuments, loadReminders, loadActivities],
  );

  useEffect(() => {
    loadAll(true);
  }, [loadAll]);

  // Refresh silently when returning to the tab or window
  useEffect(() => {
    const handleRefresh = () => {
      if (document.visibilityState === "visible") {
        loadAll(false);
      }
    };
    window.addEventListener("focus", handleRefresh);
    document.addEventListener("visibilitychange", handleRefresh);
    return () => {
      window.removeEventListener("focus", handleRefresh);
      document.removeEventListener("visibilitychange", handleRefresh);
    };
  }, [loadAll]);

  // Poll silently while any uploaded document is still processing
  useEffect(() => {
    if (
      !documents.some((doc) =>
        ["uploaded", "processing"].includes(doc.processing_status),
      )
    ) {
      return;
    }
    const timer = window.setTimeout(() => void loadDocuments(false), 2000);
    return () => window.clearTimeout(timer);
  }, [documents, loadDocuments]);

  const recentDocuments = useMemo(() => {
    return [...documents]
      .sort(
        (a, b) =>
          new Date(b.uploaded_at).getTime() - new Date(a.uploaded_at).getTime(),
      )
      .slice(0, 4);
  }, [documents]);

  const recentDocumentRows = useMemo<DocumentRowItem[]>(() => {
    return recentDocuments.map((doc) => {
      const extLabel = doc.file_extension.toUpperCase();
      const meta =
        doc.page_count != null
          ? `${extLabel} · ${doc.page_count} ${doc.page_count === 1 ? "page" : "pages"}`
          : doc.segment_count > 0
            ? `${extLabel} · ${doc.segment_count} ${doc.segment_count === 1 ? "segment" : "segments"}`
            : `${extLabel} · ${formatSize(doc.file_size_bytes)}`;

      return {
        id: doc.id,
        name: doc.original_filename,
        type: doc.file_extension,
        meta,
        date: formatUploadDateTime(doc.uploaded_at),
        status: statusLabel(doc.processing_status),
      };
    });
  }, [recentDocuments]);

  const upcomingDeadlines = useMemo(
    () => groupUpcomingDeadlines(reminders),
    [reminders],
  );

  const readyDocsCount = useMemo(
    () => documents.filter((d) => d.processing_status === "completed").length,
    [documents],
  );

  const totalSegments = useMemo(
    () => documents.reduce((acc, doc) => acc + (doc.segment_count || 0), 0),
    [documents],
  );

  const uploadedThisMonth = useMemo(() => {
    const now = new Date();
    return documents.filter((d) => {
      const dt = new Date(d.uploaded_at);
      return (
        dt.getFullYear() === now.getFullYear() &&
        dt.getMonth() === now.getMonth()
      );
    }).length;
  }, [documents]);

  const todayFormatted = useMemo(
    () =>
      new Intl.DateTimeFormat(undefined, {
        weekday: "long",
        month: "long",
        day: "numeric",
        year: "numeric",
      }).format(new Date()),
    [],
  );

  const cards = [
    {
      label: "Documents",
      value: docsLoading ? "—" : docsError ? "!" : String(documents.length),
      detail: docsLoading
        ? "Loading workspace..."
        : docsError
          ? "Could not load documents"
          : documents.length === 0
            ? "Upload your first document"
            : `${readyDocsCount} ready · +${uploadedThisMonth} this month`,
      icon: FileText,
      tint: "sand",
      to: "/app/documents",
    },
    {
      label: "Ready for AI chat",
      value: docsLoading ? "—" : docsError ? "!" : String(readyDocsCount),
      detail: docsLoading
        ? "Checking indexed files..."
        : docsError
          ? "Status unavailable"
          : readyDocsCount > 0
            ? `${totalSegments} extracted segments`
            : "Process a document to chat",
      icon: MessageSquareText,
      tint: "lavender",
      to: "/app/chat",
    },
    {
      label: "Upcoming deadlines",
      value: remindersLoading
        ? "—"
        : remindersError
          ? "!"
          : String(upcomingDeadlines.length),
      detail: remindersLoading
        ? "Loading deadlines..."
        : remindersError
          ? "Could not load deadlines"
          : upcomingDeadlines.length === 0
            ? "No active deadlines"
            : `Next one ${upcomingDeadlines[0].daysLabel}`,
      icon: CalendarDays,
      tint: "peach",
      to: "/app/reminders",
    },
  ];

  const greeting = useMemo(() => getLocalGreeting(), []);

  return (
    <div className="overview-page">
      <PageHeading
        eyebrow={todayFormatted}
        title={
          <>
            {greeting}, {user?.full_name.split(/\s+/)[0] ?? "there"}
            <span className="heading-period">.</span>
          </>
        }
        description="Your documents, answers and important dates — all in one place."
        action={
          <Button onClick={() => navigate("/app/documents")}>
            <Upload size={16} /> Upload document
          </Button>
        }
      />

      <motion.div
        className="stat-grid"
        initial="hidden"
        animate="visible"
        variants={{ visible: { transition: { staggerChildren: 0.07 } } }}
      >
        {cards.map(({ label, value, detail, icon: Icon, tint, to }) => (
          <motion.article
            key={label}
            className="stat-card"
            onClick={() => navigate(to)}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => {
              if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                navigate(to);
              }
            }}
            style={{ cursor: "pointer" }}
            variants={{
              hidden: { opacity: 0, y: 10 },
              visible: { opacity: 1, y: 0 },
            }}
            transition={{ duration: 0.32 }}
          >
            <div className={`stat-icon stat-icon--${tint}`}>
              <Icon size={18} strokeWidth={1.8} />
            </div>
            <div className="stat-value">{value}</div>
            <div className="stat-label">{label}</div>
            <div className="stat-detail">{detail}</div>
            <span className="stat-arrow">
              <ArrowUpRight size={15} />
            </span>
          </motion.article>
        ))}
      </motion.div>

      <div className="dashboard-grid">
        <section className="panel recent-panel">
          <div className="panel-heading">
            <SectionTitle
              title="Recent documents"
              link="View all"
              href="/app/documents"
            />
            <p>Your latest additions to the workspace.</p>
          </div>

          {docsLoading ? (
            <div className="document-list-state" role="status">
              <LoaderCircle className="is-spinning" size={16} />
              <span>Loading recent documents…</span>
            </div>
          ) : docsError ? (
            <div className="document-alert" role="alert">
              <AlertCircle size={16} />
              <span>{docsError}</span>
              <Button variant="secondary" onClick={() => void loadDocuments()}>
                <RefreshCw size={13} /> Retry
              </Button>
            </div>
          ) : recentDocumentRows.length === 0 ? (
            <div style={{ padding: "18px 0", color: "#64748b", fontSize: 13 }}>
              <p style={{ margin: "0 0 10px 0" }}>
                You haven’t uploaded any documents yet.
              </p>
              <Button
                variant="secondary"
                onClick={() => navigate("/app/documents")}
              >
                <Upload size={14} /> Upload your first document
              </Button>
            </div>
          ) : (
            <div className="document-list document-list--dashboard">
              {recentDocumentRows.map((doc) => (
                <DocumentRow
                  key={doc.id}
                  document={doc}
                  onClick={() =>
                    navigate("/app/documents", {
                      state: { openDocumentId: doc.id },
                    })
                  }
                />
              ))}
            </div>
          )}
        </section>

        <section className="panel reminder-panel">
          <div className="panel-heading">
            <SectionTitle
              title="Coming up"
              link="All reminders"
              href="/app/reminders"
            />
            <p>Confirmed deadlines from your documents.</p>
          </div>

          {remindersLoading ? (
            <div className="document-list-state" role="status">
              <LoaderCircle className="is-spinning" size={16} />
              <span>Loading upcoming deadlines…</span>
            </div>
          ) : remindersError ? (
            <div className="document-alert" role="alert">
              <AlertCircle size={16} />
              <span>{remindersError}</span>
              <Button variant="secondary" onClick={() => void loadReminders()}>
                <RefreshCw size={13} /> Retry
              </Button>
            </div>
          ) : upcomingDeadlines.length === 0 ? (
            <div style={{ padding: "18px 0", color: "#64748b", fontSize: 13 }}>
              <p style={{ margin: "0 0 10px 0" }}>
                No upcoming confirmed deadlines yet.
              </p>
              <Button
                variant="secondary"
                onClick={() => navigate("/app/documents")}
              >
                Extract deadlines from a document
              </Button>
            </div>
          ) : (
            <div className="reminder-list">
              {upcomingDeadlines.slice(0, 3).map((item) => (
                <article
                  className="reminder-item"
                  key={item.key}
                  onClick={() => navigate("/app/reminders")}
                  role="button"
                  tabIndex={0}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") {
                      e.preventDefault();
                      navigate("/app/reminders");
                    }
                  }}
                  style={{ cursor: "pointer" }}
                >
                  <div
                    className={`reminder-date-marker reminder-date-marker--${item.tone}`}
                  >
                    <CalendarDays size={16} />
                  </div>
                  <div className="reminder-copy">
                    <strong>{item.title}</strong>
                    <span>{item.documentName}</span>
                    <small title={`Target deadline (${item.timezone})`}>
                      <Clock3 size={12} /> Deadline: {item.formattedDeadline}
                    </small>
                    {item.nextAlertFormatted && (
                      <small style={{ color: "#94a3b8" }}>
                        Next email alert: {item.nextAlertFormatted} ·{" "}
                        {item.activeAlertCount} active
                        {item.sentAlertCount > 0
                          ? ` (${item.sentAlertCount} sent)`
                          : ""}
                      </small>
                    )}
                  </div>
                  <span className={`days-pill days-pill--${item.tone}`}>
                    {item.daysLabel}
                  </span>
                </article>
              ))}
            </div>
          )}
        </section>
      </div>

      <div className="lower-grid">
        <section className="quick-actions panel">
          <div className="panel-heading">
            <SectionTitle title="Pick up where you left off" />
            <p>A couple of useful next steps.</p>
          </div>
          <Link className="action-card action-card--chat" to="/app/chat">
            <span className="action-icon">
              <WandSparkles size={20} />
            </span>
            <span>
              <strong>Ask your documents</strong>
              <small>Get a clear answer with page citations.</small>
            </span>
            <ArrowRight size={17} />
          </Link>
          <button
            type="button"
            className="action-card"
            onClick={() => navigate("/app/documents")}
          >
            <span className="action-icon action-icon--neutral">
              <FilePlus2 size={20} />
            </span>
            <span>
              <strong>Add a document</strong>
              <small>PDF, DOCX and TXT files supported.</small>
            </span>
            <Plus size={17} />
          </button>
        </section>

        <section className="activity-panel panel">
          <div className="panel-heading">
            <SectionTitle
              title="Recent activity"
              link="View activity"
              href="/app/activity"
            />
            <p>A quiet log of what’s moved forward.</p>
          </div>

          {activityLoading ? (
            <div className="document-list-state" role="status">
              <LoaderCircle className="is-spinning" size={16} />
              <span>Loading activity…</span>
            </div>
          ) : activityError ? (
            <div className="document-alert" role="alert">
              <AlertCircle size={16} />
              <span>{activityError}</span>
              <Button variant="secondary" onClick={() => void loadActivities()}>
                <RefreshCw size={13} /> Retry
              </Button>
            </div>
          ) : activities.length === 0 ? (
            <p style={{ margin: "14px 0 0 0", color: "#64748b", fontSize: 13 }}>
              Recent uploads and processing events will appear here.
            </p>
          ) : (
            <div className="activity-mini">
              {activities.slice(0, 3).map((item) => (
                <div className="activity-mini-item" key={item.id}>
                  <span
                    className={`activity-dot activity-dot--${activityDotKind(item.event_type)}`}
                  />
                  <div>
                    <strong>
                      {item.document_name} — {item.title}
                    </strong>
                    <span>{formatUploadDateTime(item.created_at)}</span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
