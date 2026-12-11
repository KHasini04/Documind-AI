import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { act, cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { BrowserRouter } from "react-router";
import { ForgotPasswordPage, ResetPasswordPage } from "./PasswordResetPages";
import { requestPasswordReset, resetPassword } from "../../lib/api";

vi.mock("../../lib/api", () => ({
  requestPasswordReset: vi.fn(),
  resetPassword: vi.fn(),
}));
const token = "a".repeat(43);
const password = "synthetic-password-for-tests";
beforeEach(() => {
  vi.resetAllMocks();
  localStorage.clear();
  sessionStorage.clear();
});
afterEach(cleanup);
function showReset(hash = `#token=${token}`) {
  window.history.replaceState({}, "", `/reset-password${hash}`);
  render(
    <BrowserRouter>
      <ResetPasswordPage />
    </BrowserRouter>,
  );
}
async function fill(first = password, second = first) {
  const user = userEvent.setup();
  await user.type(screen.getByLabelText("New password"), first);
  await user.type(screen.getByLabelText("Confirm password"), second);
  return user;
}

describe("password recovery", () => {
  it("validates the email and shows pending then generic confirmation", async () => {
    let resolve!: (value: { message: string }) => void;
    vi.mocked(requestPasswordReset).mockReturnValue(
      new Promise((r) => {
        resolve = r;
      }),
    );
    render(
      <BrowserRouter>
        <ForgotPasswordPage />
      </BrowserRouter>,
    );
    const user = userEvent.setup();
    await user.click(screen.getByRole("button", { name: "Send reset link" }));
    expect(requestPasswordReset).not.toHaveBeenCalled();
    await user.type(
      screen.getByLabelText("Email address"),
      "person@example.com",
    );
    await user.click(screen.getByRole("button", { name: "Send reset link" }));
    expect(
      screen.getByRole("button", { name: "Requesting link…" }),
    ).toBeDisabled();
    await act(async () => resolve({ message: "accepted" }));
    expect(screen.getByRole("status")).toHaveTextContent(
      "not a delivery confirmation",
    );
    expect(requestPasswordReset).toHaveBeenCalledWith("person@example.com");
  });
  it("shows safe delivery configuration errors", async () => {
    vi.mocked(requestPasswordReset).mockRejectedValue({
      isAxiosError: true,
      response: { status: 503, data: { detail: "secret" } },
    });
    render(
      <BrowserRouter>
        <ForgotPasswordPage />
      </BrowserRouter>,
    );
    const user = userEvent.setup();
    await user.type(
      screen.getByLabelText("Email address"),
      "person@example.com",
    );
    await user.click(screen.getByRole("button", { name: "Send reset link" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "temporarily unavailable",
    );
    expect(screen.queryByText("secret")).not.toBeInTheDocument();
  });
  it.each(["", "#token=bad", "?token=" + token])(
    "rejects missing or malformed fragment %s",
    (hash) => {
      showReset(hash);
      expect(screen.getByRole("alert")).toHaveTextContent(
        "invalid, expired, or already used",
      );
      expect(
        screen.getByRole("link", { name: "Request a new link" }),
      ).toHaveAttribute("href", "/forgot-password");
      expect(resetPassword).not.toHaveBeenCalled();
    },
  );
  it.each([
    ["short", "short"],
    [password, "different-password"],
    ["x".repeat(129), "x".repeat(129)],
  ])("validates password and confirmation", async (first, second) => {
    showReset();
    const user = await fill(first, second);
    await user.click(screen.getByRole("button", { name: "Reset password" }));
    expect(screen.getByRole("alert")).toBeInTheDocument();
    expect(resetPassword).not.toHaveBeenCalled();
  });
  it("hides secrets, scrubs the URL, and completes the reset without browser storage", async () => {
    let resolve!: () => void;
    vi.mocked(resetPassword).mockReturnValue(
      new Promise((r) => {
        resolve = r;
      }),
    );
    showReset();
    await waitFor(() => expect(window.location.hash).toBe(""));
    const user = await fill();
    expect(screen.getByLabelText("New password")).toHaveAttribute(
      "type",
      "password",
    );
    await user.click(screen.getByRole("button", { name: "Show new password" }));
    expect(screen.getByLabelText("New password")).toHaveAttribute(
      "type",
      "text",
    );
    await user.click(screen.getByRole("button", { name: "Show confirmation" }));
    expect(screen.getByLabelText("Confirm password")).toHaveAttribute(
      "type",
      "text",
    );
    await user.click(screen.getByRole("button", { name: "Reset password" }));
    expect(
      screen.getByRole("button", { name: "Resetting password…" }),
    ).toBeDisabled();
    expect(resetPassword).toHaveBeenCalledWith(token, password);
    await act(async () => resolve());
    expect(screen.getByRole("status")).toHaveTextContent(
      "Your password has been reset",
    );
    expect(screen.queryByLabelText("New password")).not.toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Back to Login" })).toHaveAttribute(
      "href",
      "/login",
    );
    expect(localStorage.length).toBe(0);
    expect(sessionStorage.length).toBe(0);
  });
  it("shows expired/used/invalid token errors and offers a new link", async () => {
    vi.mocked(resetPassword).mockRejectedValue({
      isAxiosError: true,
      response: { status: 400 },
    });
    showReset();
    const user = await fill();
    await user.click(screen.getByRole("button", { name: "Reset password" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "invalid, expired, or already used",
    );
    expect(screen.queryByLabelText("New password")).not.toBeInTheDocument();
  });
  it("allows retry after a network failure without exposing error data", async () => {
    vi.mocked(resetPassword).mockRejectedValue(new Error("secret"));
    showReset();
    const user = await fill();
    await user.click(screen.getByRole("button", { name: "Reset password" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Check your connection",
    );
    expect(
      screen.getByRole("button", { name: "Reset password" }),
    ).toBeEnabled();
  });
});
