import { useCallback, useEffect, useState } from "react";
import {
  AlertCircle,
  Bell,
  BellRing,
  Calendar,
  CheckCircle2,
  Clock,
  FileText,
  LoaderCircle,
  RefreshCw,
  Search,
  Trash2,
  X,
} from "lucide-react";
import { motion } from "motion/react";
import { Link } from "react-router";
import { Button, PageHeading } from "../../components/Primitives";
import {
  deleteReminder,
  listReminders,
  updateReminder,
  type ScheduledReminderRecord,
} from "../../lib/api";

export function RemindersPage() {
  const [tab, setTab] = useState<"upcoming" | "pending" | "sent" | "failed" | "all">("upcoming");
  const [reminders, setReminders] = useState<ScheduledReminderRecord[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [statusMsg, setStatusMsg] = useState("");

  // Edit / Reschedule Modal state
  const [editingReminder, setEditingReminder] = useState<ScheduledReminderRecord | null>(null);
  const [editTitle, setEditTitle] = useState("");
  const [editAction, setEditAction] = useState("");
  const [editLeadTime, setEditLeadTime] = useState("1_day");
  const [editTimezone, setEditTimezone] = useState("Asia/Kolkata");
  const [savingEdit, setSavingEdit] = useState(false);

  const fetchReminders = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const res = await listReminders();
      setReminders(res.items);
    } catch {
      setError("Failed to load scheduled reminders.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void fetchReminders();
  }, [fetchReminders]);

  const handleDismiss = async (reminder: ScheduledReminderRecord) => {
    try {
      const updated = await updateReminder(reminder.id, { delivery_status: "dismissed" });
      setReminders((prev) => prev.map((r) => (r.id === reminder.id ? updated : r)));
      setStatusMsg(`Dismissed reminder: "${reminder.title}".`);
    } catch {
      setError("Could not dismiss reminder.");
    }
  };

  const handleCancel = async (reminder: ScheduledReminderRecord) => {
    try {
      const updated = await updateReminder(reminder.id, { delivery_status: "cancelled" });
      setReminders((prev) => prev.map((r) => (r.id === reminder.id ? updated : r)));
      setStatusMsg(`Cancelled reminder: "${reminder.title}".`);
    } catch {
      setError("Could not cancel reminder.");
    }
  };

  const handleDelete = async (reminder: ScheduledReminderRecord) => {
    try {
      await deleteReminder(reminder.id);
      setReminders((prev) => prev.filter((r) => r.id !== reminder.id));
      setStatusMsg(`Deleted reminder: "${reminder.title}".`);
    } catch {
      setError("Could not delete reminder.");
    }
  };

  const openEditModal = (r: ScheduledReminderRecord) => {
    setEditingReminder(r);
    setEditTitle(r.title);
    setEditAction(r.action_required || "");
    setEditLeadTime(r.lead_time_option);
    setEditTimezone(r.timezone || "Asia/Kolkata");
  };

  const handleSaveEdit = async () => {
    if (!editingReminder) return;
    setSavingEdit(true);
    try {
      const updated = await updateReminder(editingReminder.id, {
        title: editTitle.trim(),
        action_required: editAction.trim() || undefined,
        lead_time_option: editLeadTime as any,
        timezone: editTimezone,
      });
      setReminders((prev) => prev.map((r) => (r.id === editingReminder.id ? updated : r)));
      setStatusMsg(`Updated reminder: "${updated.title}".`);
      setEditingReminder(null);
    } catch {
      setError("Could not save reminder changes.");
    } finally {
      setSavingEdit(false);
    }
  };

  // Filter items
  const now = new Date();
  const filtered = reminders.filter((r) => {
    const matchesQuery =
      r.title.toLowerCase().includes(query.toLowerCase()) ||
      (r.document_name && r.document_name.toLowerCase().includes(query.toLowerCase()));
    if (!matchesQuery) return false;

    if (tab === "upcoming") {
      return (
        r.delivery_status === "pending" ||
        (new Date(r.due_date_utc) > now && r.delivery_status !== "cancelled")
      );
    }
    if (tab === "pending") return r.delivery_status === "pending" || r.delivery_status === "claimed";
    if (tab === "sent") return r.delivery_status === "sent";
    if (tab === "failed") return r.delivery_status === "failed";
    return true; // 'all'
  });

  const nextReminder = reminders
    .filter((r) => r.delivery_status === "pending")
    .sort((a, b) => new Date(a.reminder_time_utc).getTime() - new Date(b.reminder_time_utc).getTime())[0];

  return (
    <div className="reminders-page-container">
      <PageHeading
        eyebrow="Automated Alerts & Scheduling"
        title="Reminders Dashboard"
        description="Review, reschedule, and manage email alerts for deadlines and events extracted from your documents."
        action={
          <Button variant="secondary" onClick={() => void fetchReminders()} disabled={loading}>
            <RefreshCw size={14} className={loading ? "is-spinning" : ""} /> Refresh
          </Button>
        }
      />

      {statusMsg && (
        <div
          style={{
            padding: "10px 14px",
            background: "#eff6ff",
            color: "#1e40af",
            borderRadius: 8,
            fontSize: 14,
            marginBottom: 16,
            display: "flex",
            alignItems: "center",
            gap: 8,
          }}
        >
          <CheckCircle2 size={16} /> {statusMsg}
        </div>
      )}

      {error && (
        <div className="document-alert" role="alert" style={{ marginBottom: 16 }}>
          <AlertCircle size={16} /> {error}
        </div>
      )}

      {nextReminder && (
        <div className="reminder-overview" style={{ marginBottom: 20 }}>
          <div className="reminder-overview-icon">
            <BellRing size={20} />
          </div>
          <div style={{ flex: 1 }}>
            <span style={{ fontSize: 11, fontWeight: 700, letterSpacing: "0.05em", color: "#2563eb" }}>
              UP NEXT
            </span>
            <strong style={{ display: "block", fontSize: 16, margin: "2px 0", color: "#0f172a" }}>
              {nextReminder.title}
            </strong>
            <small style={{ color: "#64748b" }}>
              {nextReminder.document_name} · Alert scheduled for{" "}
              {new Date(nextReminder.reminder_time_utc).toLocaleDateString(undefined, {
                month: "short",
                day: "numeric",
                hour: "2-digit",
                minute: "2-digit",
              })}
            </small>
          </div>
          <span className="up-next-date">
            <b>{new Date(nextReminder.due_date_utc).getDate()}</b>
            <small>
              {new Date(nextReminder.due_date_utc).toLocaleString("default", { month: "short" }).toUpperCase()}
            </small>
          </span>
        </div>
      )}

      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          flexWrap: "wrap",
          gap: 12,
          marginBottom: 16,
        }}
      >
        <div className="page-tabs" role="tablist" style={{ margin: 0 }}>
          <button
            role="tab"
            aria-selected={tab === "upcoming"}
            className={tab === "upcoming" ? "page-tab page-tab--active" : "page-tab"}
            onClick={() => setTab("upcoming")}
          >
            Upcoming
          </button>
          <button
            role="tab"
            aria-selected={tab === "pending"}
            className={tab === "pending" ? "page-tab page-tab--active" : "page-tab"}
            onClick={() => setTab("pending")}
          >
            Pending Delivery (
            {reminders.filter((r) => r.delivery_status === "pending" || r.delivery_status === "claimed").length})
          </button>
          <button
            role="tab"
            aria-selected={tab === "sent"}
            className={tab === "sent" ? "page-tab page-tab--active" : "page-tab"}
            onClick={() => setTab("sent")}
          >
            Sent ({reminders.filter((r) => r.delivery_status === "sent").length})
          </button>
          <button
            role="tab"
            aria-selected={tab === "failed"}
            className={tab === "failed" ? "page-tab page-tab--active" : "page-tab"}
            onClick={() => setTab("failed")}
          >
            Failed ({reminders.filter((r) => r.delivery_status === "failed").length})
          </button>
          <button
            role="tab"
            aria-selected={tab === "all"}
            className={tab === "all" ? "page-tab page-tab--active" : "page-tab"}
            onClick={() => setTab("all")}
          >
            All ({reminders.length})
          </button>
        </div>

        <div style={{ position: "relative", minWidth: 220 }}>
          <Search size={14} style={{ position: "absolute", left: 10, top: 10, color: "#94a3b8" }} />
          <input
            type="text"
            placeholder="Search reminders…"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            style={{
              padding: "7px 10px 7px 32px",
              borderRadius: 6,
              border: "1px solid #cbd5e1",
              fontSize: 13,
              width: "100%",
            }}
          />
        </div>
      </div>

      {loading ? (
        <div className="document-list-state" role="status" style={{ padding: 60 }}>
          <LoaderCircle className="is-spinning" size={24} /> Loading your reminders…
        </div>
      ) : filtered.length === 0 ? (
        <div
          style={{
            textAlign: "center",
            padding: "60px 20px",
            background: "#ffffff",
            borderRadius: 12,
            border: "1px solid #e2e8f0",
          }}
        >
          <Bell size={36} style={{ margin: "0 auto 12px", opacity: 0.35, color: "#2563eb" }} />
          <h3 style={{ margin: "0 0 6px 0", fontSize: 16 }}>No reminders found</h3>
          <p style={{ color: "#64748b", margin: "0 0 16px 0", fontSize: 14 }}>
            {query
              ? "Try another search keyword."
              : "Open a document in the library and use 'Intelligence' to extract deadlines and schedule alerts."}
          </p>
          <Link to="/app/documents">
            <Button>Go to Document Library</Button>
          </Link>
        </div>
      ) : (
        <div className="reminder-cards-grid" style={{ display: "flex", flexDirection: "column", gap: 12 }}>
          {filtered.map((reminder) => {
            const dueDate = new Date(reminder.due_date_utc);
            const reminderDate = new Date(reminder.reminder_time_utc);
            const statusColor =
              reminder.delivery_status === "sent"
                ? "#15803d"
                : reminder.delivery_status === "pending"
                ? "#2563eb"
                : reminder.delivery_status === "failed"
                ? "#b91c1c"
                : "#64748b";

            return (
              <motion.article
                key={reminder.id}
                initial={{ opacity: 0, y: 6 }}
                animate={{ opacity: 1, y: 0 }}
                style={{
                  background: "#ffffff",
                  border: "1px solid #e2e8f0",
                  borderRadius: 10,
                  padding: "16px 20px",
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  flexWrap: "wrap",
                  gap: 16,
                  boxShadow: "0 1px 3px rgba(0,0,0,0.03)",
                }}
              >
                <div style={{ flex: 1, minWidth: 260 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4 }}>
                    <span
                      style={{
                        fontSize: 11,
                        fontWeight: 700,
                        textTransform: "uppercase",
                        padding: "2px 8px",
                        borderRadius: 4,
                        background: `${statusColor}14`,
                        color: statusColor,
                      }}
                    >
                      {reminder.delivery_status}
                    </span>
                    <span
                      style={{
                        fontSize: 11,
                        color: "#64748b",
                        background: "#f1f5f9",
                        padding: "2px 6px",
                        borderRadius: 4,
                      }}
                    >
                      Lead: {reminder.lead_time_option.replace("_", " ")}
                    </span>
                  </div>

                  <h3 style={{ fontSize: 16, margin: "2px 0 6px 0", color: "#0f172a" }}>
                    {reminder.title}
                  </h3>

                  <div style={{ display: "flex", flexWrap: "wrap", gap: 14, fontSize: 13, color: "#475569" }}>
                    <span>
                      <Calendar size={13} style={{ display: "inline", verticalAlign: "-2px", marginRight: 4 }} />
                      Due: <strong>{dueDate.toLocaleDateString()}</strong>
                    </span>
                    <span>
                      <Clock size={13} style={{ display: "inline", verticalAlign: "-2px", marginRight: 4 }} />
                      Alert time: {reminderDate.toLocaleString()}
                    </span>
                    {reminder.document_name && (
                      <span>
                        <FileText size={13} style={{ display: "inline", verticalAlign: "-2px", marginRight: 4 }} />
                        {reminder.document_name}
                      </span>
                    )}
                  </div>

                  {reminder.action_required && (
                    <p style={{ margin: "6px 0 0 0", fontSize: 12, color: "#334155" }}>
                      <strong>Action:</strong> {reminder.action_required}
                    </p>
                  )}

                  {reminder.failure_reason && (
                    <p style={{ margin: "6px 0 0 0", fontSize: 12, color: "#b91c1c" }}>
                      <strong>Error:</strong> {reminder.failure_reason}
                    </p>
                  )}
                </div>

                <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                  {reminder.delivery_status === "pending" && (
                    <>
                      <button
                        className="button button--secondary"
                        style={{ fontSize: 12, height: 32 }}
                        onClick={() => openEditModal(reminder)}
                      >
                        Reschedule
                      </button>
                      <button
                        className="button button--secondary"
                        style={{ fontSize: 12, height: 32 }}
                        onClick={() => void handleDismiss(reminder)}
                        title="Dismiss reminder notification"
                      >
                        Dismiss
                      </button>
                    </>
                  )}
                  {reminder.delivery_status !== "cancelled" && reminder.delivery_status !== "sent" && (
                    <button
                      className="button button--secondary"
                      style={{ fontSize: 12, height: 32 }}
                      onClick={() => void handleCancel(reminder)}
                      title="Cancel reminder"
                    >
                      Cancel
                    </button>
                  )}
                  <button
                    className="icon-button"
                    style={{ color: "#94a3b8" }}
                    onClick={() => void handleDelete(reminder)}
                    title="Delete reminder record"
                  >
                    <Trash2 size={16} />
                  </button>
                </div>
              </motion.article>
            );
          })}
        </div>
      )}

      {/* Edit / Reschedule Modal */}
      {editingReminder && (
        <div
          className="modal-backdrop"
          role="presentation"
          onMouseDown={() => setEditingReminder(null)}
        >
          <section
            className="modal-card"
            role="dialog"
            aria-modal="true"
            aria-labelledby="edit-rem-title"
            onMouseDown={(e) => e.stopPropagation()}
            style={{ maxWidth: 480, width: "90%" }}
          >
            <button
              className="modal-close icon-button"
              onClick={() => setEditingReminder(null)}
              aria-label="Close edit modal"
            >
              <X size={18} />
            </button>

            <p className="page-eyebrow">Modify Alert</p>
            <h2 id="edit-rem-title" style={{ fontSize: 18, margin: "4px 0 16px 0" }}>
              Reschedule Reminder
            </h2>

            <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
              <div>
                <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>
                  Title:
                </label>
                <input
                  type="text"
                  value={editTitle}
                  onChange={(e) => setEditTitle(e.target.value)}
                  style={{ width: "100%", padding: "8px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 14 }}
                />
              </div>

              <div>
                <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>
                  Lead Time:
                </label>
                <select
                  value={editLeadTime}
                  onChange={(e) => setEditLeadTime(e.target.value)}
                  style={{ width: "100%", padding: "8px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 14 }}
                >
                  <option value="7_days">7 days before deadline</option>
                  <option value="3_days">3 days before deadline</option>
                  <option value="1_day">1 day before deadline</option>
                  <option value="same_day">Same day of deadline</option>
                </select>
              </div>

              <div>
                <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>
                  Timezone:
                </label>
                <select
                  value={editTimezone}
                  onChange={(e) => setEditTimezone(e.target.value)}
                  style={{ width: "100%", padding: "8px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 14 }}
                >
                  <option value="Asia/Kolkata">Asia/Kolkata (IST)</option>
                  <option value="UTC">UTC</option>
                  <option value="America/New_York">America/New_York</option>
                  <option value="Europe/London">Europe/London</option>
                </select>
              </div>

              <div>
                <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>
                  Action Required:
                </label>
                <input
                  type="text"
                  value={editAction}
                  onChange={(e) => setEditAction(e.target.value)}
                  style={{ width: "100%", padding: "8px 10px", borderRadius: 6, border: "1px solid #cbd5e1", fontSize: 14 }}
                />
              </div>

              <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 12 }}>
                <Button variant="secondary" onClick={() => setEditingReminder(null)}>
                  Cancel
                </Button>
                <Button onClick={() => void handleSaveEdit()} disabled={savingEdit}>
                  {savingEdit ? "Saving…" : "Save Changes"}
                </Button>
              </div>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
