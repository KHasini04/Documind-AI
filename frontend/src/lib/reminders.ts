import type { ScheduledReminderRecord } from "./api";

export function getLocalGreeting(now: Date = new Date()): string {
  const hour = now.getHours();
  if (hour >= 5 && hour < 12) return "Good morning";
  if (hour >= 12 && hour < 17) return "Good afternoon";
  return "Good evening";
}

export interface UpcomingDeadlineGroup {
  key: string;
  title: string;
  documentId: string;
  documentName: string;
  dueDateUtc: string;
  dueMs: number;
  timezone: string;
  formattedDeadline: string;
  nextAlertFormatted: string | null;
  activeAlertCount: number;
  sentAlertCount: number;
  daysRemaining: number;
  daysLabel: string;
  tone: "urgent" | "soon" | "calm";
}

function formatInTimeZone(
  isoUtc: string,
  timeZone: string,
  options: Intl.DateTimeFormatOptions,
): string {
  try {
    return new Intl.DateTimeFormat(undefined, {
      ...options,
      timeZone,
    }).format(new Date(isoUtc));
  } catch {
    return new Intl.DateTimeFormat(undefined, options).format(new Date(isoUtc));
  }
}

function calendarDayDiffInTimeZone(
  targetIso: string,
  now: Date,
  timeZone: string,
): number {
  const toYmd = (date: Date): { y: number; m: number; d: number } => {
    try {
      const parts = new Intl.DateTimeFormat("en-CA", {
        timeZone,
        year: "numeric",
        month: "2-digit",
        day: "2-digit",
      }).formatToParts(date);
      const y = Number(parts.find((p) => p.type === "year")?.value);
      const m = Number(parts.find((p) => p.type === "month")?.value);
      const d = Number(parts.find((p) => p.type === "day")?.value);
      if (!Number.isNaN(y) && !Number.isNaN(m) && !Number.isNaN(d)) {
        return { y, m, d };
      }
    } catch {
      // Fallback to UTC calendar date if timezone is unrecognized
    }
    return {
      y: date.getUTCFullYear(),
      m: date.getUTCMonth() + 1,
      d: date.getUTCDate(),
    };
  };

  const targetYmd = toYmd(new Date(targetIso));
  const nowYmd = toYmd(now);
  const targetUtcDay = Date.UTC(targetYmd.y, targetYmd.m - 1, targetYmd.d);
  const nowUtcDay = Date.UTC(nowYmd.y, nowYmd.m - 1, nowYmd.d);
  return Math.max(0, Math.round((targetUtcDay - nowUtcDay) / 86400000));
}

export function groupUpcomingDeadlines(
  reminders: ScheduledReminderRecord[],
  now: Date = new Date(),
): UpcomingDeadlineGroup[] {
  const nowMs = now.getTime();
  const groups = new Map<
    string,
    {
      title: string;
      documentId: string;
      documentName: string;
      dueDateUtc: string;
      dueMs: number;
      timezone: string;
      activeAlerts: ScheduledReminderRecord[];
      sentAlerts: ScheduledReminderRecord[];
    }
  >();

  for (const r of reminders) {
    if (r.delivery_status === "cancelled" || r.delivery_status === "dismissed") {
      continue;
    }
    const dueMs = new Date(r.due_date_utc).getTime();
    if (Number.isNaN(dueMs) || dueMs <= nowMs) {
      continue;
    }

    const key = r.extracted_item_id
      ? `item:${r.extracted_item_id}`
      : `doc:${r.document_id}::${r.title.trim().toLowerCase()}::${r.due_date_utc}`;

    let group = groups.get(key);
    if (!group) {
      group = {
        title: r.title,
        documentId: r.document_id,
        documentName: r.document_name || "Document",
        dueDateUtc: r.due_date_utc,
        dueMs,
        timezone: r.timezone || "Asia/Kolkata",
        activeAlerts: [],
        sentAlerts: [],
      };
      groups.set(key, group);
    }

    if (r.delivery_status === "pending" || r.delivery_status === "claimed") {
      group.activeAlerts.push(r);
    } else if (r.delivery_status === "sent") {
      group.sentAlerts.push(r);
    }
  }

  const result: UpcomingDeadlineGroup[] = [];
  for (const [key, g] of groups.entries()) {
    if (g.activeAlerts.length === 0) continue;

    const daysRemaining = calendarDayDiffInTimeZone(
      g.dueDateUtc,
      now,
      g.timezone,
    );
    const daysLabel =
      daysRemaining === 0
        ? "Today"
        : daysRemaining === 1
          ? "Tomorrow"
          : `in ${daysRemaining} days`;
    const tone: "urgent" | "soon" | "calm" =
      daysRemaining <= 3 ? "urgent" : daysRemaining <= 10 ? "soon" : "calm";

    const formattedDeadline = formatInTimeZone(g.dueDateUtc, g.timezone, {
      month: "short",
      day: "numeric",
      year: "numeric",
      hour: "numeric",
      minute: "2-digit",
      timeZoneName: "short",
    });

    const sortedActive = [...g.activeAlerts].sort(
      (a, b) =>
        new Date(a.reminder_time_utc).getTime() -
        new Date(b.reminder_time_utc).getTime(),
    );
    const nextAlert =
      sortedActive.find((a) => new Date(a.reminder_time_utc).getTime() >= nowMs) ??
      sortedActive[0];
    const nextAlertFormatted = nextAlert
      ? formatInTimeZone(nextAlert.reminder_time_utc, g.timezone, {
          month: "short",
          day: "numeric",
          hour: "numeric",
          minute: "2-digit",
          timeZoneName: "short",
        })
      : null;

    result.push({
      key,
      title: g.title,
      documentId: g.documentId,
      documentName: g.documentName,
      dueDateUtc: g.dueDateUtc,
      dueMs: g.dueMs,
      timezone: g.timezone,
      formattedDeadline,
      nextAlertFormatted,
      activeAlertCount: g.activeAlerts.length,
      sentAlertCount: g.sentAlerts.length,
      daysRemaining,
      daysLabel,
      tone,
    });
  }

  return result.sort((a, b) => a.dueMs - b.dueMs);
}
