import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ActivityPage } from "./ActivityPage";
import {
  listActivity,
  type ActivityPage as ActivityResponse,
} from "../../lib/api";

vi.mock("../../lib/api", () => ({ listActivity: vi.fn() }));

const page = (items: ActivityResponse["items"]): ActivityResponse => ({
  items,
  limit: 30,
  offset: 0,
  total: items.length,
});

const event = {
  id: "event-1",
  document_id: "document-1",
  document_name: "Research notes.txt",
  event_type: "document_processing_completed" as const,
  title: "Document processing completed",
  created_at: "2026-11-14T10:30:00Z",
};

describe("ActivityPage", () => {
  beforeEach(() => vi.clearAllMocks());

  it("shows a loading state while activity is fetched", async () => {
    vi.mocked(listActivity).mockReturnValue(new Promise(() => undefined));
    render(<ActivityPage />);
    expect(screen.getByRole("status")).toHaveTextContent("Loading activity");
  });

  it("renders real event details and searches through the API", async () => {
    const user = userEvent.setup();
    vi.mocked(listActivity).mockResolvedValue(page([event]));
    render(<ActivityPage />);

    expect(
      await screen.findByText("Document processing completed"),
    ).toBeInTheDocument();
    expect(screen.getByText("Research notes.txt")).toBeInTheDocument();
    expect(screen.getByText("Completed")).toBeInTheDocument();
    expect(screen.getByText(/14 Nov 2026/)).toBeInTheDocument();
    await user.type(
      screen.getByRole("textbox", { name: "Search activity" }),
      "Research",
    );
    await waitFor(() =>
      expect(listActivity).toHaveBeenLastCalledWith({
        limit: 30,
        offset: 0,
        search: "Research",
      }),
    );
  });

  it("shows an empty state when the API has no events", async () => {
    vi.mocked(listActivity).mockResolvedValue(page([]));
    render(<ActivityPage />);
    expect(await screen.findByText("No activity yet")).toBeInTheDocument();
  });

  it("shows an error and retries the request", async () => {
    const user = userEvent.setup();
    vi.mocked(listActivity)
      .mockRejectedValueOnce(new Error("offline"))
      .mockResolvedValueOnce(page([event]));
    render(<ActivityPage />);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Activity couldn’t be loaded",
    );
    await user.click(screen.getByRole("button", { name: "Retry" }));
    expect(await screen.findByText("Research notes.txt")).toBeInTheDocument();
    expect(listActivity).toHaveBeenCalledTimes(2);
  });
});
