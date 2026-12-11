import { beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";

const remindersApi = vi.hoisted(() => ({
  listReminders: vi.fn(),
  updateReminder: vi.fn(),
  deleteReminder: vi.fn(),
}));

vi.mock("../../lib/api", () => remindersApi);

import { RemindersPage } from "./RemindersPage";
import type { ScheduledReminderRecord } from "../../lib/api";

const mockReminder = (
  overrides: Partial<ScheduledReminderRecord> = {},
): ScheduledReminderRecord => ({
  id: "rem-1",
  user_id: "user-1",
  document_id: "doc-1",
  document_name: "FarmDirect_Report.docx",
  extracted_item_id: "item-1",
  title: "Project Submission Deadline",
  description: "Final documentation upload",
  action_required: "Submit report on portal",
  due_date_utc: "2026-05-28T12:00:00Z",
  reminder_time_utc: "2026-05-27T12:00:00Z",
  lead_time_option: "1_day",
  timezone: "Asia/Kolkata",
  delivery_status: "pending",
  attempt_count: 0,
  sent_at: null,
  next_retry_at: null,
  failure_reason: null,
  created_at: "2026-05-01T00:00:00Z",
  ...overrides,
});

describe("RemindersPage", () => {
  beforeEach(() => {
    remindersApi.listReminders.mockReset().mockResolvedValue({
      items: [
        mockReminder(),
        mockReminder({
          id: "rem-2",
          title: "Symposium Presentation",
          delivery_status: "sent",
          sent_at: "2026-05-10T10:00:00Z",
        }),
      ],
      total: 2,
    });
    remindersApi.updateReminder.mockReset().mockImplementation((id, payload) =>
      Promise.resolve(mockReminder({ id, ...payload })),
    );
    remindersApi.deleteReminder.mockReset().mockResolvedValue(undefined);
  });

  it("renders page title and upcoming reminders list", async () => {
    render(
      <MemoryRouter>
        <RemindersPage />
      </MemoryRouter>,
    );

    expect(screen.getByText("Reminders Dashboard")).toBeInTheDocument();

    await waitFor(() => {
      expect(screen.getAllByText("Project Submission Deadline").length).toBeGreaterThan(0);
    });

    expect(screen.getAllByText("FarmDirect_Report.docx").length).toBeGreaterThan(0);
  });

  it("switches tabs between Upcoming, Sent, and All", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <RemindersPage />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getAllByText("Project Submission Deadline").length).toBeGreaterThan(0);
    });

    // Switch to 'Sent' tab
    const sentTab = screen.getByRole("tab", { name: /Sent/i });
    await user.click(sentTab);

    await waitFor(() => {
      expect(screen.getByText("Symposium Presentation")).toBeInTheDocument();
    });
  });

  it("opens reschedule modal and updates reminder", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <RemindersPage />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getAllByText("Project Submission Deadline").length).toBeGreaterThan(0);
    });

    const rescheduleBtn = screen.getByRole("button", { name: /Reschedule/i });
    await user.click(rescheduleBtn);

    expect(screen.getByRole("heading", { name: /Reschedule Reminder/i })).toBeInTheDocument();

    const saveBtn = screen.getByRole("button", { name: /Save Changes/i });
    await user.click(saveBtn);

    await waitFor(() => {
      expect(remindersApi.updateReminder).toHaveBeenCalledWith(
        "rem-1",
        expect.objectContaining({
          title: "Project Submission Deadline",
        }),
      );
    });
  });

  it("allows dismissing a pending reminder", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <RemindersPage />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getAllByText("Project Submission Deadline").length).toBeGreaterThan(0);
    });

    const dismissBtn = screen.getByRole("button", { name: /Dismiss/i });
    await user.click(dismissBtn);

    await waitFor(() => {
      expect(remindersApi.updateReminder).toHaveBeenCalledWith("rem-1", {
        delivery_status: "dismissed",
      });
    });
  });
});
