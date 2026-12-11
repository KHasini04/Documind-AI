import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes, useLocation } from "react-router";

const documentApi = vi.hoisted(() => ({
  deleteDocument: vi.fn(),
  getDocumentContent: vi.fn(),
  listDocuments: vi.fn(),
  uploadDocument: vi.fn(),
}));

vi.mock("../../lib/api", () => documentApi);

import { DocumentsPage } from "./DocumentsPage";
import type { DocumentRecord } from "../../lib/api";

const record = (overrides: Partial<DocumentRecord> = {}): DocumentRecord => ({
  id: "doc-1",
  original_filename: "quarterly-report.pdf",
  file_extension: "pdf",
  mime_type: "application/pdf",
  file_size_bytes: 2048,
  processing_status: "completed",
  processing_error: null,
  uploaded_at: "2026-11-13T00:00:00Z",
  processed_at: "2026-11-13T00:00:03Z",
  segment_count: 1,
  ...overrides,
});

beforeEach(() => {
  documentApi.deleteDocument.mockReset().mockResolvedValue(undefined);
  documentApi.getDocumentContent.mockReset().mockResolvedValue({
    id: "doc-1",
    processing_status: "completed",
    processing_error: null,
    segments: [
      {
        ordinal: 0,
        text: "A synthetic passage from page one.",
        source_kind: "pdf_page",
        source_index: 1,
        page_number: 1,
      },
    ],
  });
  documentApi.listDocuments.mockReset().mockResolvedValue([]);
  documentApi.uploadDocument.mockReset().mockResolvedValue(record());
});

afterEach(() => cleanup());

function LocationStateProbe() {
  const location = useLocation();
  return (
    <output data-testid="navigation-state">
      {JSON.stringify(location.state)}
    </output>
  );
}

function renderDocuments() {
  return render(
    <MemoryRouter initialEntries={["/app/documents"]}>
      <Routes>
        <Route path="/app/documents" element={<DocumentsPage />} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("My Documents", () => {
  it("opens the existing extracted-text modal from navigation state and consumes that state", async () => {
    documentApi.listDocuments.mockResolvedValue([record()]);
    render(
      <MemoryRouter
        initialEntries={[
          { pathname: "/app/documents", state: { openDocumentId: "doc-1" } },
        ]}
      >
        <Routes>
          <Route
            path="/app/documents"
            element={
              <>
                <DocumentsPage />
                <LocationStateProbe />
              </>
            }
          />
        </Routes>
      </MemoryRouter>,
    );
    expect(
      await screen.findByRole("dialog", { name: "quarterly-report.pdf" }),
    ).toBeInTheDocument();
    expect(
      await screen.findByText("A synthetic passage from page one."),
    ).toBeInTheDocument();
    await waitFor(() =>
      expect(screen.getByTestId("navigation-state")).toHaveTextContent("null"),
    );
    expect(documentApi.getDocumentContent).toHaveBeenCalledWith("doc-1");
  });

  it("renders the real empty state and offers upload", async () => {
    renderDocuments();
    expect(
      await screen.findByRole("heading", { name: "Your library is ready" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: "Add your first document" }),
    ).toBeInTheDocument();
  });

  it("uploads a chosen file and renders its processing state", async () => {
    const user = userEvent.setup();
    const uploaded = record({
      processing_status: "processing",
      segment_count: 0,
    });
    documentApi.listDocuments
      .mockResolvedValueOnce([])
      .mockResolvedValue([uploaded]);
    documentApi.uploadDocument.mockImplementation(
      async (_file: File, onProgress?: (value: number) => void) => {
        onProgress?.(64);
        return uploaded;
      },
    );
    renderDocuments();
    const file = new File(["synthetic text"], "quarterly-report.pdf", {
      type: "application/pdf",
    });

    await user.upload(
      screen.getByLabelText("Choose a PDF, DOCX or TXT document"),
      file,
    );

    expect(documentApi.uploadDocument).toHaveBeenCalledWith(
      file,
      expect.any(Function),
    );
    expect(
      await screen.findByText("Processing", { selector: ".status-chip" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("status")).toHaveTextContent(
      /text extraction has started/i,
    );
  });

  it("shows source provenance with extracted text", async () => {
    documentApi.listDocuments.mockResolvedValue([record()]);
    const user = userEvent.setup();
    renderDocuments();

    await user.click(
      await screen.findByRole("button", {
        name: "View extracted text for quarterly-report.pdf",
      }),
    );

    expect(await screen.findByText("Page 1")).toBeInTheDocument();
    expect(
      screen.getByText("A synthetic passage from page one."),
    ).toBeInTheDocument();
  });

  it("shows deletion confirmation and deletes only after confirmation", async () => {
    documentApi.listDocuments.mockResolvedValue([
      record({
        processing_status: "failed",
        processing_error: "No extractable text.",
      }),
    ]);
    const user = userEvent.setup();
    renderDocuments();

    await user.click(
      await screen.findByRole("button", {
        name: "Delete quarterly-report.pdf",
      }),
    );
    expect(screen.getByRole("dialog")).toHaveTextContent("Remove this file?");
    await user.click(screen.getByRole("button", { name: "Cancel" }));
    expect(documentApi.deleteDocument).not.toHaveBeenCalled();

    await user.click(
      screen.getByRole("button", { name: "Delete quarterly-report.pdf" }),
    );
    await user.click(screen.getByRole("button", { name: "Delete document" }));
    await waitFor(() =>
      expect(documentApi.deleteDocument).toHaveBeenCalledWith("doc-1"),
    );
    expect(
      await screen.findByRole("heading", { name: "Your library is ready" }),
    ).toBeInTheDocument();
  });

  it("supports retry after the document list fails", async () => {
    documentApi.listDocuments
      .mockRejectedValueOnce(new Error("offline"))
      .mockResolvedValue([]);
    const user = userEvent.setup();
    renderDocuments();

    expect(await screen.findByRole("alert")).toHaveTextContent(
      /check your connection/i,
    );
    await user.click(screen.getByRole("button", { name: "Retry" }));
    expect(
      await screen.findByRole("heading", { name: "Your library is ready" }),
    ).toBeInTheDocument();
  });
});
