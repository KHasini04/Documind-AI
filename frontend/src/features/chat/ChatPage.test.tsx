import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes, useLocation } from "react-router";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ChatPage } from "./ChatPage";
import { askDocumentQuestion, listDocuments, type DocumentRecord } from "../../lib/api";

vi.mock("../../lib/api", () => ({
  listDocuments: vi.fn(),
  askDocumentQuestion: vi.fn(),
}));

const docs: DocumentRecord[] = [
  {
    id: "ready-old",
    original_filename: "Old report.pdf",
    file_extension: "pdf",
    mime_type: "application/pdf",
    file_size_bytes: 2048,
    processing_status: "completed",
    processing_error: null,
    uploaded_at: "2026-11-10T10:00:00Z",
    processed_at: "2026-11-10T10:01:00Z",
    segment_count: 2,
  },
  {
    id: "ready-new",
    original_filename: "2451-24-737-068 case study report.pdf",
    file_extension: "pdf",
    mime_type: "application/pdf",
    file_size_bytes: 4096,
    processing_status: "completed",
    processing_error: null,
    uploaded_at: "2026-11-13T10:00:00Z",
    processed_at: "2026-11-13T10:01:00Z",
    segment_count: 5,
  },
  {
    id: "pending",
    original_filename: "Pending.docx",
    file_extension: "docx",
    mime_type:
      "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    file_size_bytes: 1024,
    processing_status: "processing",
    processing_error: null,
    uploaded_at: "2026-11-14T10:00:00Z",
    processed_at: null,
    segment_count: 0,
  },
];

function LocationProbe() {
  const location = useLocation();
  return (
    <output data-testid="route-state">{JSON.stringify(location.state)}</output>
  );
}

function renderChat() {
  return render(
    <MemoryRouter initialEntries={["/app/chat"]}>
      <Routes>
        <Route path="/app/chat" element={<ChatPage />} />
        <Route
          path="/app/documents"
          element={
            <>
              <h1>My Documents</h1>
              <LocationProbe />
            </>
          }
        />
      </Routes>
    </MemoryRouter>,
  );
}

describe("ChatPage documents and options", () => {
  beforeEach(() => vi.resetAllMocks());

  it("loads the user's documents and selects the newest Ready document", async () => {
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    expect(
      await screen.findByText("2451-24-737-068 case study report.pdf"),
    ).toBeInTheDocument();
    expect(screen.getByText("Ready")).toBeInTheDocument();
    expect(
      screen.getByRole("option", { name: /2451-24-737-068/ }),
    ).toHaveProperty("selected", true);
  });

  it("switches documents, clearing chat text and input", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    const selector = await screen.findByRole("combobox", {
      name: "Select chat document",
    });
    await user.type(
      screen.getByRole("textbox", {
        name: "Ask a question about your document",
      }),
      "draft",
    );
    await user.selectOptions(selector, "ready-old");
    expect(screen.getByText("Old report.pdf")).toBeInTheDocument();
    expect(screen.getByText("Start a new conversation")).toBeInTheDocument();
    expect(
      screen.getByRole("textbox", {
        name: "Ask a question about your document",
      }),
    ).toHaveValue("");
    expect(screen.getByText("No citations yet")).toBeInTheDocument();
  });

  it("submits a question, renders grounded answer and interactive citations", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    vi.mocked(askDocumentQuestion).mockResolvedValue({
      document_id: "ready-new",
      question: "What is the key finding?",
      answer: "The study demonstrates high multilingual accuracy [1].",
      citations: [
        {
          citation_id: 1,
          document_id: "ready-new",
          chunk_id: "chunk-1234",
          page_number: 2,
          source_kind: "paragraph",
          source_index: 1,
          quote: "The study demonstrates high multilingual accuracy across English, Telugu and Hindi.",
        },
      ],
      retrieval_method_used: "hybrid",
      insufficient_evidence: false,
      model_name: "gemini-2.5-flash",
    });

    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");

    const input = screen.getByRole("textbox", {
      name: "Ask a question about your document",
    });
    await user.type(input, "What is the key finding?");
    await user.click(screen.getByRole("button", { name: "Send question" }));

    const answers = await screen.findAllByText(
      /The study demonstrates high multilingual accuracy/,
    );
    expect(answers.length).toBeGreaterThan(0);
    expect(screen.getByRole("button", { name: "Citation 1" })).toBeInTheDocument();
    expect(screen.getByText("Citation [1]")).toBeInTheDocument();
    expect(screen.getByText("Page 2")).toBeInTheDocument();
    expect(screen.getByText(/The study demonstrates high multilingual accuracy across/)).toBeInTheDocument();
  });

  it("renders source preview drawer and updates active citation on click", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    vi.mocked(askDocumentQuestion).mockResolvedValue({
      document_id: "ready-new",
      question: "Summarize findings",
      answer: "FarmDirect connects farmers [1] and provides analytics [2].",
      citations: [
        {
          citation_id: 1,
          document_id: "ready-new",
          chunk_id: "chunk-1",
          page_number: 2,
          source_kind: "paragraph",
          source_index: 1,
          quote: "FarmDirect connects farmers and customers directly.",
        },
        {
          citation_id: 2,
          document_id: "ready-new",
          chunk_id: "chunk-2",
          page_number: 3,
          source_kind: "paragraph",
          source_index: 2,
          quote: "The system provides sales and demand analytics.",
        },
      ],
      retrieval_method_used: "summary_full_document",
      insufficient_evidence: false,
      model_name: "gemini-3.5-flash-lite",
    });

    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");

    const input = screen.getByRole("textbox", {
      name: "Ask a question about your document",
    });
    await user.type(input, "Summarize findings");
    await user.click(screen.getByRole("button", { name: "Send question" }));

    // Both citation pills rendered
    const cit1 = await screen.findByRole("button", { name: "Citation 1" });
    const cit2 = screen.getByRole("button", { name: "Citation 2" });
    expect(cit1).toBeInTheDocument();
    expect(cit2).toBeInTheDocument();

    // Default active is citation 1
    expect(screen.getByText("Citation [1]")).toBeInTheDocument();
    expect(screen.getByText(/FarmDirect connects farmers and customers/)).toBeInTheDocument();

    // Click citation 2 pill -> switches active preview to citation 2
    await user.click(cit2);
    expect(screen.getByText("Citation [2]")).toBeInTheDocument();
    expect(screen.getByText(/The system provides sales and demand analytics/)).toBeInTheDocument();
  });

  it("handles insufficient evidence responses properly", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    vi.mocked(askDocumentQuestion).mockResolvedValue({
      document_id: "ready-new",
      question: "What is the budget?",
      answer: "INSUFFICIENT_EVIDENCE: The document contains no financial figures.",
      citations: [],
      retrieval_method_used: "hybrid",
      insufficient_evidence: true,
      model_name: "gemini-2.5-flash",
    });

    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");

    const input = screen.getByRole("textbox", {
      name: "Ask a question about your document",
    });
    await user.type(input, "What is the budget?");
    await user.click(screen.getByRole("button", { name: "Send question" }));

    expect(
      await screen.findByText(/Insufficient document evidence for a complete answer/),
    ).toBeInTheDocument();
  });

  it("shows real file details from the menu", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");
    await user.click(
      screen.getByRole("button", { name: "Conversation options" }),
    );
    await user.click(
      screen.getByRole("menuitem", { name: "View document details" }),
    );
    const dialog = screen.getByRole("dialog", {
      name: "2451-24-737-068 case study report.pdf",
    });
    expect(within(dialog).getByDisplayValue("PDF")).toBeInTheDocument();
    expect(within(dialog).getByDisplayValue("4 KB")).toBeInTheDocument();
    expect(within(dialog).getByDisplayValue("Ready")).toBeInTheDocument();
    expect(
      within(dialog).getByDisplayValue(/Nov 13, 2026|13 Nov 2026/),
    ).toBeInTheDocument();
  });

  it("navigates with the selected id for the existing text preview", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");
    await user.click(
      screen.getByRole("button", { name: "Conversation options" }),
    );
    await user.click(
      screen.getByRole("menuitem", { name: "View extracted text" }),
    );
    expect(
      await screen.findByRole("heading", { name: "My Documents" }),
    ).toBeInTheDocument();
    expect(screen.getByTestId("route-state")).toHaveTextContent(
      '"openDocumentId":"ready-new"',
    );
  });

  it("removes a document from chat only and retains it in the selector", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");
    await user.click(
      screen.getByRole("button", { name: "Conversation options" }),
    );
    await user.click(
      screen.getByRole("menuitem", { name: "Remove from chat" }),
    );
    expect(screen.getByText("Choose a document to begin")).toBeInTheDocument();
    expect(
      screen.getByRole("option", { name: /2451-24-737-068/ }),
    ).toBeInTheDocument();
    expect(listDocuments).toHaveBeenCalledTimes(1);
  });

  it("closes the menu with Escape and preserves New conversation", async () => {
    const user = userEvent.setup();
    vi.mocked(listDocuments).mockResolvedValue(docs);
    renderChat();
    await screen.findByText("2451-24-737-068 case study report.pdf");
    await user.click(
      screen.getByRole("button", { name: "Conversation options" }),
    );
    expect(screen.getByRole("menu")).toBeInTheDocument();
    await user.keyboard("{Escape}");
    expect(screen.queryByRole("menu")).not.toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /New conversation/ }));
    expect(screen.getByText("Start a new conversation")).toBeInTheDocument();
  });

  it("handles loading, empty and error states", async () => {
    let resolveList!: (items: DocumentRecord[]) => void;
    vi.mocked(listDocuments).mockReturnValue(
      new Promise((resolve) => {
        resolveList = resolve;
      }),
    );
    const view = renderChat();
    expect(screen.getByText("Loading your documents…")).toBeInTheDocument();
    resolveList([]);
    expect(
      await screen.findByText("Upload a document to start a document chat."),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Go to My Documents" }),
    ).toHaveAttribute("href", "/app/documents");

    vi.mocked(listDocuments).mockRejectedValue(new Error("offline"));
    view.unmount();
    renderChat();
    await waitFor(() =>
      expect(
        screen.getByText("Your documents could not be loaded. Try again."),
      ).toBeInTheDocument(),
    );
  });
});
