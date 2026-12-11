import { useEffect, useState } from "react";
import axios from "axios";
import {
  AlertCircle,
  Bell,
  Calendar,
  Check,
  CheckCircle2,
  Clock,
  LoaderCircle,
  Mail,
  Sparkles,
  X,
} from "lucide-react";
import { useAuth } from "../../auth/useAuth";
import { Button } from "../../components/Primitives";
import {
  createBatchReminders,
  extractDocumentIntelligence,
  getDocumentIntelligence,
  updateExtractedItem,
  type DocumentRecord,
  type ExtractedIntelligenceItem,
} from "../../lib/api";

interface Props {
  document: DocumentRecord;
  onClose: () => void;
  onOpenReminders?: () => void;
}

export function DocumentIntelligenceModal({
  document,
  onClose,
}: Props) {
  const [tab, setTab] = useState<
    "deadline" | "event" | "action_item" | "entity" | "all"
  >("deadline");
  const [items, setItems] = useState<ExtractedIntelligenceItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [extracting, setExtracting] = useState(false);
  const [hasExtracted, setHasExtracted] = useState(false);
  const [error, setError] = useState("");
  const [statusMsg, setStatusMsg] = useState("");
  const [extractionMethod, setExtractionMethod] = useState<string | null>(null);
  const [extractionNotes, setExtractionNotes] = useState<string | null>(null);

  const { user } = useAuth();
  // Reminder scheduling modal state for a selected item
  const [selectedForReminder, setSelectedForReminder] =
    useState<ExtractedIntelligenceItem | null>(null);
  const [selectedLeadTimes, setSelectedLeadTimes] = useState<
    ("7_days" | "3_days" | "1_day")[]
  >(["7_days", "3_days", "1_day"]);
  const [enableCustom, setEnableCustom] = useState(false);
  const [customDateTime, setCustomDateTime] = useState("");
  const [notificationTime, setNotificationTime] = useState("09:00");
  const [timezone, setTimezone] = useState("Asia/Kolkata");
  const [actionInput, setActionInput] = useState("");
  const [scheduling, setScheduling] = useState(false);
  const [reminderError, setReminderError] = useState("");

  useEffect(() => {
    let active = true;
    async function load() {
      setLoading(true);
      setError("");
      try {
        const res = await getDocumentIntelligence(document.id);
        if (active) {
          setItems(res.items);
          setExtractionMethod(res.extraction_method || null);
          setExtractionNotes(res.extraction_notes || null);
          if (res.items.length > 0) {
            setHasExtracted(true);
          } else {
            // Auto-trigger extraction if never run before
            void runExtraction();
          }
        }
      } catch (err: unknown) {
        if (active) {
          if (axios.isAxiosError(err) && typeof err.response?.data?.detail === "string") {
            setError(err.response.data.detail);
          } else {
            setError("Could not load document intelligence items.");
          }
        }
      } finally {
        if (active) setLoading(false);
      }
    }
    void load();
    return () => {
      active = false;
    };
  }, [document.id]);

  const runExtraction = async () => {
    setExtracting(true);
    setError("");
    setStatusMsg("");
    try {
      const res = await extractDocumentIntelligence(document.id);
      setItems(res.items);
      setExtractionMethod(res.extraction_method || null);
      setExtractionNotes(res.extraction_notes || null);
      setHasExtracted(true);
      if (res.total === 0) {
        setStatusMsg(res.extraction_notes || "Analysis complete: 0 items detected in document.");
      } else {
        setStatusMsg(`Extracted ${res.total} intelligence items.`);
      }
    } catch (err: unknown) {
      let msg = "Intelligence extraction failed. Please try again.";
      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail;
        if (typeof detail === "string") {
          msg = detail;
        } else if (
          err.code === "ECONNABORTED" ||
          err.message.toLowerCase().includes("timeout")
        ) {
          msg =
            "Intelligence extraction timed out while waiting for the server. Please retry in a moment.";
        } else if (!err.response) {
          msg =
            "Could not reach the backend server. Verify the API server is running and try again.";
        } else {
          msg = `Extraction error (HTTP ${err.response.status}). Please retry.`;
        }
      } else if (err instanceof Error && err.message) {
        msg = err.message;
      }
      setError(msg);
    } finally {
      setExtracting(false);
    }
  };

  const handleConfirmItem = async (item: ExtractedIntelligenceItem) => {
    try {
      const updated = await updateExtractedItem(document.id, item.id, {
        is_confirmed: true,
      });
      setItems((prev) => prev.map((it) => (it.id === item.id ? updated : it)));
      setStatusMsg(`Confirmed date for "${item.title}".`);
    } catch {
      setError("Failed to confirm item.");
    }
  };

  const toggleLeadTime = (opt: "7_days" | "3_days" | "1_day") => {
    setSelectedLeadTimes((prev) =>
      prev.includes(opt) ? prev.filter((o) => o !== opt) : [...prev, opt]
    );
  };

  const getPreviewDate = (baseDateStr: string | null | undefined, daysBefore: number, timeStr: string): string => {
    if (!baseDateStr) return `${daysBefore} days before deadline at ${timeStr}`;
    try {
      const d = new Date(baseDateStr);
      d.setDate(d.getDate() - daysBefore);
      return `${d.toLocaleDateString(undefined, { month: "short", day: "numeric", year: "numeric" })} at ${timeStr}`;
    } catch {
      return `${daysBefore} days before deadline at ${timeStr}`;
    }
  };

  const handleScheduleReminder = async () => {
    if (!selectedForReminder) return;

    const optionsToSchedule: ("7_days" | "3_days" | "1_day" | "custom")[] = [
      ...selectedLeadTimes,
    ];
    if (enableCustom) {
      if (!customDateTime) {
        setReminderError("Please provide a valid custom alert date and time.");
        return;
      }
      optionsToSchedule.push("custom");
    }

    if (optionsToSchedule.length === 0) {
      setReminderError("Please select at least one notification option.");
      return;
    }

    setScheduling(true);
    setReminderError("");
    try {
      const dueUtc =
        selectedForReminder.normalized_date ||
        new Date(Date.now() + 86400000 * 7).toISOString();

      const res = await createBatchReminders({
        document_id: document.id,
        extracted_item_id: selectedForReminder.id,
        title: selectedForReminder.title,
        due_date_utc: dueUtc,
        lead_time_options: optionsToSchedule,
        notification_time: notificationTime,
        custom_time_utc:
          enableCustom && customDateTime
            ? new Date(customDateTime).toISOString()
            : null,
        timezone,
        action_required:
          actionInput.trim() || selectedForReminder.action_required || null,
        description: selectedForReminder.description,
      });

      let msg = `Scheduled ${res.total_created} email reminder${res.total_created === 1 ? "" : "s"} for "${selectedForReminder.title}".`;
      if (res.skipped && res.skipped.length > 0) {
        msg += ` (${res.skipped.join(" ")})`;
      }
      setStatusMsg(msg);
      setSelectedForReminder(null);
    } catch (err: unknown) {
      let msg = "Failed to schedule email reminder. Please try again.";
      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail;
        if (typeof detail === "string") {
          msg = detail;
        } else if (err.response?.status) {
          msg = `Scheduling error (HTTP ${err.response.status}): ${err.message}`;
        }
      } else if (err instanceof Error) {
        msg = err.message;
      }
      setReminderError(msg);
    } finally {
      setScheduling(false);
    }
  };

  const filteredItems = items.filter((it) => {
    if (tab === "all") return true;
    if (tab === "deadline") return it.item_type === "deadline" || it.item_type === "date";
    return it.item_type === tab;
  });

  return (
    <div
      className="modal-backdrop"
      role="presentation"
      onMouseDown={onClose}
    >
      <section
        className="modal-card document-intelligence-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="doc-intel-title"
        onMouseDown={(e) => e.stopPropagation()}
        style={{ maxWidth: 840, width: "95%" }}
      >
        <button
          className="modal-close icon-button"
          onClick={onClose}
          aria-label="Close intelligence view"
        >
          <X size={18} />
        </button>

        <div className="intel-modal-header" style={{ marginBottom: 16 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <p className="page-eyebrow" style={{ display: "flex", alignItems: "center", gap: 6, margin: 0 }}>
              <Sparkles size={14} color="#2563eb" /> Document Intelligence
            </p>
            {extractionMethod && (
              <span
                className="extraction-method-badge"
                title={extractionNotes || ""}
                style={{
                  fontSize: 12,
                  fontWeight: 600,
                  padding: "2px 8px",
                  borderRadius: 12,
                  display: "inline-flex",
                  alignItems: "center",
                  gap: 4,
                  background:
                    extractionMethod.startsWith("gemini")
                      ? "#ecfdf5"
                      : extractionMethod.includes("heuristic")
                        ? "#fffbeb"
                        : "#f1f5f9",
                  color:
                    extractionMethod.startsWith("gemini")
                      ? "#047857"
                      : extractionMethod.includes("heuristic")
                        ? "#b45309"
                        : "#475569",
                  border: `1px solid ${extractionMethod.startsWith("gemini")
                    ? "#a7f3d0"
                    : extractionMethod.includes("heuristic")
                      ? "#fde68a"
                      : "#cbd5e1"
                    }`,
                }}
              >
                {extractionMethod.startsWith("gemini") ? "✨ Gemini AI" : extractionMethod.includes("heuristic") ? "⚙️ Heuristic Fallback" : "🧪 Mock Provider"}
              </span>
            )}
          </div>
          <h2 id="doc-intel-title" style={{ margin: "4px 0" }}>
            {document.original_filename}
          </h2>
          <p style={{ color: "#64748b", fontSize: 13, margin: 0 }}>
            Structured deadlines, events, entities, and action items extracted with provenance.
          </p>
        </div>

        {statusMsg && (
          <div
            style={{
              padding: "8px 12px",
              background: "#eff6ff",
              color: "#1e40af",
              borderRadius: 6,
              fontSize: 13,
              marginBottom: 12,
              display: "flex",
              alignItems: "center",
              gap: 8,
            }}
          >
            <Check size={14} /> {statusMsg}
          </div>
        )}

        {error && (
          <div
            className="document-alert"
            role="alert"
            style={{ marginBottom: 12 }}
          >
            <AlertCircle size={15} /> {error}
          </div>
        )}

        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: 12,
            borderBottom: "1px solid #e2e8f0",
            paddingBottom: 10,
            marginBottom: 16,
          }}
        >
          <div className="page-tabs" role="tablist" style={{ margin: 0, border: "none" }}>
            <button
              role="tab"
              aria-selected={tab === "deadline"}
              className={tab === "deadline" ? "page-tab page-tab--active" : "page-tab"}
              onClick={() => setTab("deadline")}
            >
              Deadlines & Dates
            </button>
            <button
              role="tab"
              aria-selected={tab === "event"}
              className={tab === "event" ? "page-tab page-tab--active" : "page-tab"}
              onClick={() => setTab("event")}
            >
              Events
            </button>
            <button
              role="tab"
              aria-selected={tab === "action_item"}
              className={tab === "action_item" ? "page-tab page-tab--active" : "page-tab"}
              onClick={() => setTab("action_item")}
            >
              Action Items
            </button>
            <button
              role="tab"
              aria-selected={tab === "entity"}
              className={tab === "entity" ? "page-tab page-tab--active" : "page-tab"}
              onClick={() => setTab("entity")}
            >
              Entities
            </button>
            <button
              role="tab"
              aria-selected={tab === "all"}
              className={tab === "all" ? "page-tab page-tab--active" : "page-tab"}
              onClick={() => setTab("all")}
            >
              All ({items.length})
            </button>
          </div>

          <Button
            variant="secondary"
            onClick={() => void runExtraction()}
            disabled={extracting}
          >
            {extracting ? (
              <>
                <LoaderCircle className="is-spinning" size={14} /> Extracting…
              </>
            ) : (
              <>
                <Sparkles size={14} /> Re-extract
              </>
            )}
          </Button>
        </div>

        {loading ? (
          <div className="document-list-state" role="status" style={{ padding: 40 }}>
            <LoaderCircle className="is-spinning" size={20} /> Loading intelligence items…
          </div>
        ) : extracting && filteredItems.length === 0 ? (
          <div className="document-list-state" role="status" style={{ padding: 40 }}>
            <LoaderCircle className="is-spinning" size={20} /> Analyzing document for deadlines, events, and entities…
          </div>
        ) : error ? (
          <div style={{ textAlign: "center", padding: "40px 20px", color: "#b91c1c" }}>
            <AlertCircle size={36} style={{ margin: "0 auto 8px", color: "#b91c1c" }} />
            <p style={{ margin: "0 0 6px 0", fontWeight: 600, color: "#991b1b" }}>
              Extraction failed
            </p>
            <p style={{ margin: "0 0 16px 0", fontSize: 13, color: "#b91c1c", maxWidth: 500, marginLeft: "auto", marginRight: "auto" }}>
              {error}
            </p>
            <Button variant="secondary" onClick={() => void runExtraction()} disabled={extracting}>
              Retry Extraction
            </Button>
          </div>
        ) : filteredItems.length === 0 ? (
          <div style={{ textAlign: "center", padding: "40px 20px", color: "#64748b" }}>
            {hasExtracted ? (
              <>
                <CheckCircle2 size={36} style={{ margin: "0 auto 8px", color: "#16a34a" }} />
                <p style={{ margin: "0 0 6px 0", fontWeight: 600, color: "#1e293b" }}>
                  No {tab === "all" ? "intelligence items" : tab.replace("_", " ")} detected
                </p>
                <p style={{ margin: "0 0 16px 0", fontSize: 13, color: "#64748b" }}>
                  {extractionNotes || "Document analysis finished successfully. No date-bound obligations or events were found in this section."}
                </p>
                <Button variant="secondary" onClick={() => void runExtraction()} disabled={extracting}>
                  Re-run Extraction
                </Button>
              </>
            ) : (
              <>
                <Sparkles size={36} style={{ margin: "0 auto 8px", color: "#2563eb", opacity: 0.8 }} />
                <p style={{ margin: "0 0 6px 0", fontWeight: 600, color: "#1e293b" }}>
                  Ready to analyze document
                </p>
                <p style={{ margin: "0 0 16px 0", fontSize: 13, color: "#64748b" }}>
                  Scan this document for deadlines, scheduled dates, and action items.
                </p>
                <Button variant="secondary" onClick={() => void runExtraction()} disabled={extracting}>
                  Extract Intelligence
                </Button>
              </>
            )}
          </div>
        ) : (
          <div
            className="intel-items-list"
            style={{
              maxHeight: "55vh",
              overflowY: "auto",
              display: "flex",
              flexDirection: "column",
              gap: 12,
              paddingRight: 6,
            }}
          >
            {filteredItems.map((item) => (
              <article
                key={item.id}
                style={{
                  border: "1px solid #e2e8f0",
                  borderRadius: 8,
                  padding: "14px 16px",
                  background: "#ffffff",
                  boxShadow: "0 1px 2px rgba(0,0,0,0.03)",
                }}
              >
                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "flex-start",
                    gap: 12,
                  }}
                >
                  <div>
                    <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4 }}>
                      <span
                        style={{
                          textTransform: "uppercase",
                          fontSize: 10,
                          fontWeight: 700,
                          padding: "2px 6px",
                          borderRadius: 4,
                          background:
                            item.item_type === "deadline"
                              ? "#fef2f2"
                              : item.item_type === "event"
                                ? "#eff6ff"
                                : item.item_type === "action_item"
                                  ? "#fefce8"
                                  : "#f1f5f9",
                          color:
                            item.item_type === "deadline"
                              ? "#b91c1c"
                              : item.item_type === "event"
                                ? "#1d4ed8"
                                : item.item_type === "action_item"
                                  ? "#a16207"
                                  : "#475569",
                        }}
                      >
                        {item.item_type.replace("_", " ")}
                      </span>
                      {item.page_number && (
                        <span style={{ fontSize: 11, color: "#94a3b8" }}>
                          Page {item.page_number}
                        </span>
                      )}
                      {item.is_ambiguous && (
                        <span
                          style={{
                            fontSize: 11,
                            color: "#c2410c",
                            background: "#fff7ed",
                            padding: "1px 6px",
                            borderRadius: 4,
                            border: "1px solid #fed7aa",
                          }}
                        >
                          ⚠️ Ambiguous Date
                        </span>
                      )}
                    </div>
                    <h3 style={{ fontSize: 15, margin: "0 0 6px 0", color: "#0f172a" }}>
                      {item.title}
                    </h3>
                  </div>

                  <div style={{ display: "flex", gap: 8 }}>
                    {item.requires_confirmation && !item.is_confirmed && (
                      <button
                        className="button button--secondary"
                        style={{ fontSize: 12, padding: "4px 8px", height: 30 }}
                        onClick={() => void handleConfirmItem(item)}
                      >
                        <Check size={12} /> Confirm Date
                      </button>
                    )}
                    {(item.item_type === "deadline" ||
                      item.item_type === "event" ||
                      (item.item_type === "action_item" &&
                        Boolean(item.normalized_date || item.raw_date_str))) && (
                        <button
                          className="button button--primary"
                          style={{ fontSize: 12, padding: "4px 10px", height: 30, display: "flex", alignItems: "center", gap: 4 }}
                          onClick={() => {
                            setSelectedForReminder(item);
                            setActionInput(item.action_required || "");
                            setSelectedLeadTimes(["7_days", "3_days", "1_day"]);
                            setEnableCustom(false);
                            setCustomDateTime("");
                            setNotificationTime("09:00");
                            setReminderError("");
                          }}
                        >
                          <Bell size={12} /> Set Reminder
                        </button>
                      )}
                  </div>
                </div>

                {item.raw_date_str && (
                  <p style={{ margin: "4px 0", fontSize: 13, color: "#334155" }}>
                    <Calendar size={13} style={{ display: "inline", verticalAlign: "-2px", marginRight: 4 }} />
                    <strong>Date:</strong> {item.raw_date_str}
                    {item.normalized_date && (
                      <span style={{ color: "#64748b", marginLeft: 6 }}>
                        (Normalized: {new Date(item.normalized_date).toLocaleDateString()})
                      </span>
                    )}
                  </p>
                )}

                {item.ambiguity_reason && (
                  <p style={{ margin: "4px 0", fontSize: 12, color: "#c2410c" }}>
                    <strong>Note:</strong> {item.ambiguity_reason}
                  </p>
                )}

                {item.action_required && (
                  <p style={{ margin: "4px 0", fontSize: 13, color: "#334155" }}>
                    <strong>Required Action:</strong> {item.action_required}
                  </p>
                )}

                {item.supporting_quote && (
                  <div
                    style={{
                      margin: "8px 0 0 0",
                      padding: "8px 12px",
                      background: "#f8fafc",
                      borderLeft: "3px solid #cbd5e1",
                      borderRadius: "0 6px 6px 0",
                      fontSize: 12,
                      color: "#475569",
                      fontStyle: "italic",
                    }}
                  >
                    "{item.supporting_quote}"
                  </div>
                )}
              </article>
            ))}
          </div>
        )}

        {/* Schedule Reminder Sub-Modal */}
        {selectedForReminder && (
          <div
            className="modal-backdrop"
            role="presentation"
            onMouseDown={() => setSelectedForReminder(null)}
          >
            <section
              className="modal-card"
              role="dialog"
              aria-modal="true"
              aria-labelledby="reminder-sched-title"
              onMouseDown={(e) => e.stopPropagation()}
              style={{ maxWidth: 540, width: "92%" }}
            >
              <button
                className="modal-close icon-button"
                onClick={() => setSelectedForReminder(null)}
                aria-label="Close reminder dialog"
              >
                <X size={18} />
              </button>

              <div style={{ display: "flex", alignItems: "center", gap: 6, marginBottom: 4 }}>
                <Bell size={14} color="#2563eb" />
                <p className="page-eyebrow" style={{ margin: 0 }}>Automated Email Reminders</p>
              </div>
              <h2 id="reminder-sched-title" style={{ fontSize: 18, margin: "2px 0 8px 0", color: "#0f172a" }}>
                {selectedForReminder.title}
              </h2>

              <div style={{ background: "#f8fafc", padding: "8px 12px", borderRadius: 6, marginBottom: 14, fontSize: 13, color: "#334155", border: "1px solid #e2e8f0" }}>
                <Calendar size={13} style={{ display: "inline", verticalAlign: "-2px", marginRight: 6, color: "#64748b" }} />
                <strong>Target Deadline:</strong> {selectedForReminder.raw_date_str || (selectedForReminder.normalized_date ? new Date(selectedForReminder.normalized_date).toLocaleDateString() : "Unspecified")}
              </div>

              {reminderError && (
                <div
                  className="document-alert"
                  role="alert"
                  style={{ marginBottom: 14 }}
                >
                  <AlertCircle size={15} /> {reminderError}
                </div>
              )}

              <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
                {/* 3 Default Checkboxes: 7 days, 3 days, 1 day */}
                <div>
                  <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6, color: "#1e293b" }}>
                    Notification Schedule (Default 3 Reminders):
                  </label>
                  <div style={{ display: "flex", flexDirection: "column", gap: 8, background: "#ffffff", padding: "10px 12px", borderRadius: 6, border: "1px solid #cbd5e1" }}>
                    <label style={{ display: "flex", alignItems: "flex-start", gap: 8, fontSize: 13, cursor: "pointer" }}>
                      <input
                        type="checkbox"
                        checked={selectedLeadTimes.includes("7_days")}
                        onChange={() => toggleLeadTime("7_days")}
                        style={{ marginTop: 2 }}
                      />
                      <div>
                        <strong>7 days before deadline</strong>
                        <div style={{ fontSize: 11, color: "#64748b" }}>
                          {getPreviewDate(selectedForReminder.normalized_date, 7, notificationTime)}
                        </div>
                      </div>
                    </label>

                    <label style={{ display: "flex", alignItems: "flex-start", gap: 8, fontSize: 13, cursor: "pointer" }}>
                      <input
                        type="checkbox"
                        checked={selectedLeadTimes.includes("3_days")}
                        onChange={() => toggleLeadTime("3_days")}
                        style={{ marginTop: 2 }}
                      />
                      <div>
                        <strong>3 days before deadline</strong>
                        <div style={{ fontSize: 11, color: "#64748b" }}>
                          {getPreviewDate(selectedForReminder.normalized_date, 3, notificationTime)}
                        </div>
                      </div>
                    </label>

                    <label style={{ display: "flex", alignItems: "flex-start", gap: 8, fontSize: 13, cursor: "pointer" }}>
                      <input
                        type="checkbox"
                        checked={selectedLeadTimes.includes("1_day")}
                        onChange={() => toggleLeadTime("1_day")}
                        style={{ marginTop: 2 }}
                      />
                      <div>
                        <strong>1 day before deadline</strong>
                        <div style={{ fontSize: 11, color: "#64748b" }}>
                          {getPreviewDate(selectedForReminder.normalized_date, 1, notificationTime)}
                        </div>
                      </div>
                    </label>
                  </div>
                </div>

                {/* Custom Reminder Option */}
                <div>
                  <label style={{ display: "flex", alignItems: "center", gap: 8, fontSize: 13, fontWeight: 600, cursor: "pointer", marginBottom: 6 }}>
                    <input
                      type="checkbox"
                      checked={enableCustom}
                      onChange={(e) => setEnableCustom(e.target.checked)}
                    />
                    <span>Custom reminder date & time</span>
                  </label>
                  {enableCustom && (
                    <input
                      type="datetime-local"
                      value={customDateTime}
                      onChange={(e) => setCustomDateTime(e.target.value)}
                      style={{ width: "100%", padding: "8px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 13, marginTop: 4 }}
                    />
                  )}
                </div>

                {/* Configurable Default Notification Time & Timezone */}
                <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 12 }}>
                  <div>
                    <label
                      htmlFor="default-reminder-notification-time"
                      style={{ fontSize: 12, fontWeight: 600, display: "flex", alignItems: "center", gap: 4, marginBottom: 4 }}
                    >
                      <Clock size={12} /> Default Reminder Notification Time:
                    </label>
                    <input
                      id="default-reminder-notification-time"
                      type="time"
                      value={notificationTime}
                      onChange={(e) => setNotificationTime(e.target.value)}
                      style={{ width: "100%", padding: "7px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 13 }}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: "block", marginBottom: 4 }}>
                      Timezone:
                    </label>
                    <select
                      value={timezone}
                      onChange={(e) => setTimezone(e.target.value)}
                      style={{ width: "100%", padding: "7px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 13 }}
                    >
                      <option value="Asia/Kolkata">Asia/Kolkata (IST)</option>
                      <option value="UTC">UTC</option>
                      <option value="America/New_York">America/New_York (EST)</option>
                      <option value="Europe/London">Europe/London (GMT)</option>
                    </select>
                  </div>
                </div>

                {/* Recipient Email Info */}
                <div style={{ background: "#f1f5f9", padding: "10px 12px", borderRadius: 6, border: "1px solid #e2e8f0", fontSize: 12, color: "#334155" }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 6, fontWeight: 600, color: "#0f172a", marginBottom: 2 }}>
                    <Mail size={13} color="#2563eb" /> Registered Email Recipient:
                  </div>
                  <div>{user?.email || "Current authenticated user"}</div>
                  <div style={{ fontSize: 11, color: "#64748b", marginTop: 2 }}>
                    Notifications will be sent via automated email delivery.
                  </div>
                </div>

                {/* Action Notes */}
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, display: "block", marginBottom: 4 }}>
                    Required Action Notes (Optional):
                  </label>
                  <input
                    type="text"
                    placeholder="e.g. Complete fee payment on portal"
                    value={actionInput}
                    onChange={(e) => setActionInput(e.target.value)}
                    style={{ width: "100%", padding: "7px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 13 }}
                  />
                </div>

                <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 8 }}>
                  <Button variant="secondary" onClick={() => setSelectedForReminder(null)}>
                    Cancel
                  </Button>
                  <Button onClick={() => void handleScheduleReminder()} disabled={scheduling}>
                    {scheduling ? (
                      <>
                        <LoaderCircle className="is-spinning" size={13} style={{ marginRight: 6 }} /> Scheduling…
                      </>
                    ) : (
                      "Schedule Reminders"
                    )}
                  </Button>
                </div>
              </div>
            </section>
          </div>
        )}
      </section>
    </div>
  );
}
