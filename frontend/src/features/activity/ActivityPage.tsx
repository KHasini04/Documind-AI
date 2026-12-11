import { useEffect, useState } from "react";
import axios from "axios";
import {
  Activity,
  AlertCircle,
  CheckCircle2,
  FileUp,
  LoaderCircle,
  Search,
  Trash2,
} from "lucide-react";
import { motion } from "motion/react";
import { Button, PageHeading } from "../../components/Primitives";
import { listActivity, type ActivityEvent } from "../../lib/api";

const PAGE_SIZE = 30;
const iconMap = {
  document_uploaded: FileUp,
  document_processing_completed: CheckCircle2,
  document_processing_failed: AlertCircle,
  document_deleted: Trash2,
} as const;
const statusLabels = {
  document_uploaded: "Uploaded",
  document_processing_completed: "Completed",
  document_processing_failed: "Failed",
  document_deleted: "Deleted",
} as const;

function formatDate(value: string): string {
  return new Intl.DateTimeFormat(undefined, {
    month: "short",
    day: "numeric",
    year: "numeric",
    hour: "numeric",
    minute: "2-digit",
  }).format(new Date(value));
}

function activityError(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;
    if (typeof detail === "string") return detail;
  }
  return "Activity couldn’t be loaded. Check your connection and try again.";
}

export function ActivityPage() {
  const [query, setQuery] = useState("");
  const [items, setItems] = useState<ActivityEvent[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [loadingMore, setLoadingMore] = useState(false);
  const [error, setError] = useState("");
  const [reload, setReload] = useState(0);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError("");
    const timer = window.setTimeout(() => {
      void listActivity({ limit: PAGE_SIZE, offset: 0, search: query.trim() })
        .then((page) => {
          if (cancelled) return;
          setItems(page.items);
          setTotal(page.total);
          setOffset(page.items.length);
        })
        .catch((reason: unknown) => {
          if (!cancelled) setError(activityError(reason));
        })
        .finally(() => {
          if (!cancelled) setLoading(false);
        });
    }, 180);
    return () => {
      cancelled = true;
      window.clearTimeout(timer);
    };
  }, [query, reload]);

  const loadMore = async () => {
    setLoadingMore(true);
    setError("");
    try {
      const page = await listActivity({
        limit: PAGE_SIZE,
        offset,
        search: query.trim(),
      });
      setItems((current) => [...current, ...page.items]);
      setOffset((current) => current + page.items.length);
      setTotal(page.total);
    } catch (reason) {
      setError(activityError(reason));
    } finally {
      setLoadingMore(false);
    }
  };

  return (
    <div>
      <PageHeading
        eyebrow="The paper trail"
        title="Activity"
        description="A clear timeline of what’s happened in your workspace."
      />
      <label className="field-search activity-search">
        <Search size={16} />
        <input
          aria-label="Search activity"
          placeholder="Search by document or event..."
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
      </label>
      <div className="activity-date-heading">
        <span>RECENT ACTIVITY</span>
        <span>
          {total} {total === 1 ? "event" : "events"}
        </span>
      </div>
      <section className="activity-timeline" aria-live="polite">
        {loading ? (
          <div className="activity-state" role="status">
            <LoaderCircle size={20} className="activity-spinner" />
            Loading activity…
          </div>
        ) : error ? (
          <div className="activity-state activity-state--error" role="alert">
            <p>{error}</p>
            <Button
              variant="secondary"
              onClick={() => setReload((value) => value + 1)}
            >
              Retry
            </Button>
          </div>
        ) : items.length ? (
          <>
            {items.map((item) => {
              const Icon = iconMap[item.event_type] ?? Activity;
              const tone = item.event_type.endsWith("failed")
                ? "failed"
                : item.event_type.split("_").at(-1);
              return (
                <motion.article
                  className="activity-entry"
                  key={item.id}
                  layout
                  initial={{ opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.22 }}
                >
                  <div
                    className={`activity-entry-icon activity-entry-icon--${tone}`}
                  >
                    <Icon size={16} />
                  </div>
                  <div className="activity-entry-copy">
                    <strong>{item.title}</strong>
                    <p>{item.document_name}</p>
                    <span
                      className={`activity-status activity-status--${tone}`}
                    >
                      {statusLabels[item.event_type]}
                    </span>
                  </div>
                  <time dateTime={item.created_at}>
                    {formatDate(item.created_at)}
                  </time>
                </motion.article>
              );
            })}
            {offset < total && (
              <div className="activity-load-more">
                <Button
                  variant="secondary"
                  onClick={() => void loadMore()}
                  disabled={loadingMore}
                >
                  {loadingMore ? "Loading…" : "Load more"}
                </Button>
              </div>
            )}
          </>
        ) : (
          <motion.div
            className="past-empty activity-empty"
            key="activity-empty"
            initial={{ opacity: 0, y: 6 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <h3>{query.trim() ? "No matching activity" : "No activity yet"}</h3>
            <p>
              {query.trim()
                ? "Try another document name or event."
                : "Document uploads, processing results and deletions will appear here."}
            </p>
          </motion.div>
        )}
      </section>
    </div>
  );
}
