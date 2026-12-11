import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router";

const mockApi = vi.hoisted(() => ({
  listDocuments: vi.fn(),
  listReminders: vi.fn(),
  listActivity: vi.fn(),
  getDocumentIntelligence: vi.fn(),
  extractDocumentIntelligence: vi.fn(),
  createBatchReminders: vi.fn(),
  updateExtractedItem: vi.fn(),
}));

vi.mock("../../lib/api", () => mockApi);
vi.mock("../../auth/useAuth", () => ({
  useAuth: () => ({
    user: {
      id: "user-1",
      email: "student@example.com",
      full_name: "Hasini K",
      is_verified: true,
      created_at: "2026-11-01T00:00:00Z",
    },
  }),
}));

import { OverviewPage } from "./OverviewPage";
import { getLocalGreeting, groupUpcomingDeadlines } from "../../lib/reminders";
import { DocumentIntelligenceModal } from "../documents/DocumentIntelligenceModal";
import type { DocumentRecord, ScheduledReminderRecord } from "../../lib/api";

beforeEach(() => {
  mockApi.listDocuments.mockReset();
  mockApi.listReminders.mockReset();
  mockApi.listActivity.mockReset();
  mockApi.getDocumentIntelligence.mockReset();
});

afterEach(() => {
  cleanup();
});

function renderOverview(initialEntry = "/app") {
  return render(
    <MemoryRouter initialEntries={[initialEntry]}>
      <Routes>
        <Route path="/app" element={<OverviewPage />} />
        <Route path="/app/documents" element={<div>Documents Destination</div>} />
        <Route path="/app/reminders" element={<div>Reminders Destination</div>} />
        <Route path="/app/activity" element={<div>Activity Destination</div>} />
        <Route path="/app/chat" element={<div>Chat Destination</div>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("groupUpcomingDeadlines", () => {
  it("groups 7d, 3d, 1d, and custom alerts for one deadline and retains deadlines with sent + pending alerts", () => {
    const now = new Date("2026-12-10T06:00:00Z"); // Dec 10, 11:30 AM IST

    const reminders: ScheduledReminderRecord[] = [
      // Past deadline -> excluded
      {
        id: "r-past",
        user_id: "user-1",
        document_id: "doc-old",
        document_name: "Old_Circular.pdf",
        extracted_item_id: "item-past",
        title: "Expired Fee Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-01T12:30:00Z",
        reminder_time_utc: "2026-11-30T03:30:00Z",
        lead_time_option: "1_day",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-11-20T00:00:00Z",
      },
      // Cancelled deadline -> excluded
      {
        id: "r-cancelled",
        user_id: "user-1",
        document_id: "doc-cancel",
        document_name: "Cancelled_Notice.pdf",
        extracted_item_id: "item-cancel",
        title: "Cancelled Event",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-20T12:30:00Z",
        reminder_time_utc: "2026-12-19T03:30:00Z",
        lead_time_option: "1_day",
        timezone: "Asia/Kolkata",
        delivery_status: "cancelled",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
      // Upcoming Deadline B (Dec 18) with 7d already sent + 3d pending
      {
        id: "r-b-7",
        user_id: "user-1",
        document_id: "doc-exam",
        document_name: "exam_notification.txt",
        extracted_item_id: "item-b",
        title: "Fee Payment Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-18T12:30:00Z",
        reminder_time_utc: "2026-12-11T03:30:00Z",
        lead_time_option: "7_days",
        timezone: "Asia/Kolkata",
        delivery_status: "sent",
        attempt_count: 1,
        sent_at: "2026-12-09T03:30:00Z",
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
      {
        id: "r-b-3",
        user_id: "user-1",
        document_id: "doc-exam",
        document_name: "exam_notification.txt",
        extracted_item_id: "item-b",
        title: "Fee Payment Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-18T12:30:00Z",
        reminder_time_utc: "2026-12-15T03:30:00Z",
        lead_time_option: "3_days",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
      // Nearest Upcoming Deadline A (Dec 15) with 3 pending alerts
      {
        id: "r-a-7",
        user_id: "user-1",
        document_id: "doc-exam",
        document_name: "exam_notification.txt",
        extracted_item_id: "item-a",
        title: "Examination Registration Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-15T12:30:00Z",
        reminder_time_utc: "2026-12-08T03:30:00Z",
        lead_time_option: "7_days",
        timezone: "Asia/Kolkata",
        delivery_status: "sent",
        attempt_count: 1,
        sent_at: "2026-12-08T03:30:00Z",
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
      {
        id: "r-a-3",
        user_id: "user-1",
        document_id: "doc-exam",
        document_name: "exam_notification.txt",
        extracted_item_id: "item-a",
        title: "Examination Registration Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-15T12:30:00Z",
        reminder_time_utc: "2026-12-12T03:30:00Z",
        lead_time_option: "3_days",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
      {
        id: "r-a-1",
        user_id: "user-1",
        document_id: "doc-exam",
        document_name: "exam_notification.txt",
        extracted_item_id: "item-a",
        title: "Examination Registration Deadline",
        description: null,
        action_required: null,
        due_date_utc: "2026-12-15T12:30:00Z",
        reminder_time_utc: "2026-12-14T03:30:00Z",
        lead_time_option: "1_day",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-01T00:00:00Z",
      },
    ];

    const grouped = groupUpcomingDeadlines(reminders, now);
    expect(grouped).toHaveLength(2);

    // Nearest deadline (Dec 15) appears first
    expect(grouped[0].title).toBe("Examination Registration Deadline");
    expect(grouped[0].activeAlertCount).toBe(2);
    expect(grouped[0].sentAlertCount).toBe(1);
    expect(grouped[0].daysRemaining).toBe(5);
    expect(grouped[0].daysLabel).toBe("in 5 days");

    // Second deadline (Dec 18) still shown even though 7d was sent
    expect(grouped[1].title).toBe("Fee Payment Deadline");
    expect(grouped[1].activeAlertCount).toBe(1);
    expect(grouped[1].sentAlertCount).toBe(1);
    expect(grouped[1].daysRemaining).toBe(8);
  });
});

describe("OverviewPage live integration", () => {
  it("displays real user documents, grouped upcoming deadlines, and activity without sample data", async () => {
    const futureDue = new Date(Date.now() + 10 * 86400000).toISOString();
    const alert7d = new Date(Date.now() + 3 * 86400000).toISOString();
    const alert1d = new Date(Date.now() + 9 * 86400000).toISOString();

    const docs: DocumentRecord[] = [
      {
        id: "doc-older",
        original_filename: "Older_Notes.txt",
        file_extension: "txt",
        mime_type: "text/plain",
        file_size_bytes: 2048,
        processing_status: "completed",
        processing_error: null,
        uploaded_at: "2026-11-28T08:00:00Z",
        processed_at: "2026-11-28T08:00:05Z",
        segment_count: 14,
        page_count: null,
      },
      {
        id: "doc-newest",
        original_filename: "University_Exam_Schedule.pdf",
        file_extension: "pdf",
        mime_type: "application/pdf",
        file_size_bytes: 102400,
        processing_status: "completed",
        processing_error: null,
        uploaded_at: "2026-12-03T10:15:00Z",
        processed_at: "2026-12-03T10:15:05Z",
        segment_count: 8,
        page_count: 4,
      },
    ];

    const reminders: ScheduledReminderRecord[] = [
      {
        id: "rem-1",
        user_id: "user-1",
        document_id: "doc-newest",
        document_name: "University_Exam_Schedule.pdf",
        extracted_item_id: "item-1",
        title: "Semester Exam Registration",
        description: null,
        action_required: "Submit portal form",
        due_date_utc: futureDue,
        reminder_time_utc: alert7d,
        lead_time_option: "7_days",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-03T10:20:00Z",
      },
      {
        id: "rem-2",
        user_id: "user-1",
        document_id: "doc-newest",
        document_name: "University_Exam_Schedule.pdf",
        extracted_item_id: "item-1",
        title: "Semester Exam Registration",
        description: null,
        action_required: "Submit portal form",
        due_date_utc: futureDue,
        reminder_time_utc: alert1d,
        lead_time_option: "1_day",
        timezone: "Asia/Kolkata",
        delivery_status: "pending",
        attempt_count: 0,
        sent_at: null,
        next_retry_at: null,
        failure_reason: null,
        created_at: "2026-12-03T10:20:00Z",
      },
    ];

    mockApi.listDocuments.mockResolvedValue(docs);
    mockApi.listReminders.mockResolvedValue({ items: reminders, total: 2 });
    mockApi.listActivity.mockResolvedValue({
      items: [
        {
          id: "act-1",
          document_id: "doc-newest",
          document_name: "University_Exam_Schedule.pdf",
          event_type: "document_processing_completed",
          title: "Document processed",
          created_at: "2026-12-03T10:15:05Z",
        },
      ],
      limit: 3,
      offset: 0,
      total: 1,
    });

    const user = userEvent.setup();
    renderOverview();

    // Real documents rendered with actual filename and page count
    expect(
      (await screen.findAllByText("University_Exam_Schedule.pdf")).length,
    ).toBeGreaterThanOrEqual(1);
    expect(screen.getByText(/PDF · 4 pages/i)).toBeInTheDocument();
    expect(screen.getByText("Older_Notes.txt")).toBeInTheDocument();

    // Grouped deadline rendered ONCE even though 2 reminders exist
    const deadlineTitles = await screen.findAllByText("Semester Exam Registration");
    expect(deadlineTitles).toHaveLength(1);
    expect(screen.getByText(/2 active/i)).toBeInTheDocument();

    // Sample data and disclaimer completely gone
    expect(screen.queryByText(/Academic Handbook 2025/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/Sample dates only/i)).not.toBeInTheDocument();

    // "All reminders" navigates to /app/reminders
    await user.click(screen.getByRole("link", { name: /All reminders/i }));
    expect(await screen.findByText("Reminders Destination")).toBeInTheDocument();
  });

  it("shows explicit error states instead of sample data when API calls fail", async () => {
    mockApi.listDocuments.mockRejectedValue(new Error("Network error"));
    mockApi.listReminders.mockRejectedValue(new Error("Network error"));
    mockApi.listActivity.mockRejectedValue(new Error("Network error"));

    renderOverview();

    expect(await screen.findByText("Could not load your recent documents.")).toBeInTheDocument();
    expect(screen.getByText("Could not load upcoming deadlines.")).toBeInTheDocument();
    expect(screen.getByText("Could not load recent activity.")).toBeInTheDocument();
    expect(screen.queryByText(/Academic Handbook 2025/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/Scholarship application closes/i)).not.toBeInTheDocument();
  });
});

describe("DocumentIntelligenceModal notification time label clarity", () => {
  it("labels the schedule time input as Default Reminder Notification Time", async () => {
    mockApi.getDocumentIntelligence.mockResolvedValue({
      document_id: "doc-1",
      items: [
        {
          id: "item-1",
          document_id: "doc-1",
          item_type: "deadline",
          title: "Registration Deadline",
          description: null,
          action_required: "Submit form",
          entities: [],
          raw_date_str: "December 15, 2026",
          normalized_date: "2026-12-15T12:30:00Z",
          has_explicit_time: false,
          is_ambiguous: false,
          requires_confirmation: false,
          ambiguity_reason: null,
          is_confirmed: true,
          chunk_id: "c1",
          page_number: 1,
          supporting_quote: "by December 15, 2026",
          created_at: "2026-12-01T00:00:00Z",
        },
      ],
      total: 1,
      extraction_method: "gemini_llm",
    });

    const doc: DocumentRecord = {
      id: "doc-1",
      original_filename: "exam.txt",
      file_extension: "txt",
      mime_type: "text/plain",
      file_size_bytes: 500,
      processing_status: "completed",
      processing_error: null,
      uploaded_at: "2026-12-01T00:00:00Z",
      processed_at: "2026-12-01T00:00:05Z",
      segment_count: 1,
      page_count: null,
    };

    const user = userEvent.setup();
    render(
      <DocumentIntelligenceModal
        document={doc}
        onClose={vi.fn()}
      />,
    );

    const setBtn = await screen.findByRole("button", { name: /Set Reminder/i });
    await user.click(setBtn);

    await waitFor(() => {
      expect(screen.getByLabelText(/Default Reminder Notification Time:/i)).toBeInTheDocument();
      expect(screen.getByText(/Custom reminder date & time/i)).toBeInTheDocument();
    });

    mockApi.createBatchReminders.mockResolvedValue({
      created: [],
      skipped: [],
      total_created: 4,
    });

    const timeInput = screen.getByLabelText(/Default Reminder Notification Time:/i);
    await user.clear(timeInput);
    await user.type(timeInput, "10:30");

    await user.click(screen.getByLabelText(/Custom reminder date & time/i));
    const customInput = document.querySelector('input[type="datetime-local"]') as HTMLInputElement;
    expect(customInput).not.toBeNull();
    await user.type(customInput, "2026-12-10T14:15");

    await user.click(screen.getByRole("button", { name: /Schedule Reminders/i }));

    await waitFor(() => {
      expect(mockApi.createBatchReminders).toHaveBeenCalledWith(
        expect.objectContaining({
          notification_time: "10:30",
          lead_time_options: ["7_days", "3_days", "1_day", "custom"],
        }),
      );
    });
  });
});

describe("getLocalGreeting", () => {
  it("returns Good morning, Good afternoon, or Good evening according to browser-local time", () => {
    const mkDate = (h: number, m: number) => {
      const d = new Date(2026, 11, 3, h, m, 0);
      return d;
    };

    expect(getLocalGreeting(mkDate(5, 0))).toBe("Good morning");
    expect(getLocalGreeting(mkDate(11, 59))).toBe("Good morning");
    expect(getLocalGreeting(mkDate(12, 0))).toBe("Good afternoon");
    expect(getLocalGreeting(mkDate(16, 59))).toBe("Good afternoon");
    expect(getLocalGreeting(mkDate(17, 0))).toBe("Good evening");
    expect(getLocalGreeting(mkDate(23, 59))).toBe("Good evening");
    expect(getLocalGreeting(mkDate(0, 0))).toBe("Good evening");
    expect(getLocalGreeting(mkDate(4, 59))).toBe("Good evening");
  });
});

describe("DocumentIntelligenceModal empty deadline & timeout handling", () => {
  const sampleDoc: DocumentRecord = {
    id: "doc-pres",
    original_filename: "B1_Documind-AI.pdf",
    file_extension: "pdf",
    mime_type: "application/pdf",
    file_size_bytes: 50000,
    processing_status: "completed",
    processing_error: null,
    uploaded_at: "2026-12-04T09:00:00Z",
    processed_at: "2026-12-04T09:00:05Z",
    segment_count: 14,
    page_count: 15,
  };

  it("shows a clean empty deadline state while preserving extracted entities", async () => {
    mockApi.getDocumentIntelligence.mockResolvedValue({
      document_id: "doc-pres",
      items: [],
      total: 0,
      extraction_method: "gemini",
      extraction_notes: "No intelligence items extracted yet.",
    });
    mockApi.extractDocumentIntelligence.mockResolvedValue({
      document_id: "doc-pres",
      items: [
        {
          id: "ent-1",
          document_id: "doc-pres",
          item_type: "entity",
          title: "DocuMind AI",
          description: "Platform architecture",
          action_required: null,
          entities: [{ name: "DocuMind AI", role_or_type: "system" }],
          raw_date_str: null,
          normalized_date: null,
          has_explicit_time: false,
          is_ambiguous: false,
          requires_confirmation: false,
          ambiguity_reason: null,
          is_confirmed: true,
          chunk_id: "c1",
          page_number: 1,
          supporting_quote: "DocuMind AI architecture",
          created_at: "2026-12-04T09:00:10Z",
        },
      ],
      total: 1,
      extraction_method: "gemini",
      extraction_notes: "Successfully extracted 1 items using Gemini AI.",
    });

    const user = userEvent.setup();
    render(<DocumentIntelligenceModal document={sampleDoc} onClose={vi.fn()} />);

    expect(await screen.findByText(/No deadline detected/i)).toBeInTheDocument();
    expect(screen.queryByText(/Extraction failed/i)).not.toBeInTheDocument();

    await user.click(screen.getByRole("tab", { name: /^Entities$/i }));
    expect(await screen.findByText("DocuMind AI")).toBeInTheDocument();
  });

  it("displays an explicit timeout message when extraction times out", async () => {
    mockApi.getDocumentIntelligence.mockResolvedValue({
      document_id: "doc-pres",
      items: [],
      total: 0,
    });
    mockApi.extractDocumentIntelligence.mockRejectedValue({
      isAxiosError: true,
      code: "ECONNABORTED",
      message: "timeout of 10000ms exceeded",
    });

    render(<DocumentIntelligenceModal document={sampleDoc} onClose={vi.fn()} />);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      /Intelligence extraction timed out while waiting for the server/i,
    );
  });
});
