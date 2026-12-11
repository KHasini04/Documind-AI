import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";

const authApi = vi.hoisted(() => ({
  configureAuth: vi.fn(),
  requestPasswordReset: vi.fn(),
  resetPassword: vi.fn(),
  loginAccount: vi.fn(),
  logoutAccount: vi.fn(),
  refreshAuthSession: vi.fn(),
  registerAccount: vi.fn(),
  updateProfile: vi.fn(),
  listDocuments: vi.fn(),
  listReminders: vi.fn(),
  listActivity: vi.fn(),
}));

vi.mock("../lib/api", () => authApi);

import { App } from "./App";

const userRecord = {
  id: "user-1",
  email: "person@example.com",
  full_name: "Test Person",
  is_verified: false,
  created_at: "2026-11-12T00:00:00Z",
};
const session = {
  access_token: "synthetic-access-token",
  token_type: "bearer" as const,
  expires_in: 900,
  user: userRecord,
};

beforeEach(() => {
  window.history.replaceState({}, "", "/");
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true }));
  authApi.configureAuth.mockReset();
  authApi.loginAccount.mockReset().mockResolvedValue(session);
  authApi.logoutAccount.mockReset().mockResolvedValue(undefined);
  authApi.refreshAuthSession
    .mockReset()
    .mockRejectedValue({ response: { status: 401 } });
  authApi.registerAccount.mockReset().mockResolvedValue(userRecord);
  authApi.updateProfile
    .mockReset()
    .mockImplementation(async (fullName: string) => ({
      ...userRecord,
      full_name: fullName,
    }));
  authApi.listDocuments.mockReset().mockResolvedValue([]);
  authApi.listReminders.mockReset().mockResolvedValue({ items: [], total: 0 });
  authApi.listActivity.mockReset().mockResolvedValue({
    items: [],
    limit: 3,
    offset: 0,
    total: 0,
  });
});

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

describe("authentication and protected workspace", () => {
  it("navigates from Login to Forgot Password", async () => {
    window.history.replaceState({}, "", "/login");
    const user = userEvent.setup();
    render(<App />);
    await user.click(
      await screen.findByRole("link", { name: "Forgot Password?" }),
    );
    expect(
      await screen.findByRole("heading", { name: "Forgot your password?" }),
    ).toBeInTheDocument();
    expect(window.location.pathname).toBe("/forgot-password");
  });

  it("does not render protected content before session restoration finishes", async () => {
    let resolveRefresh!: (value: typeof session) => void;
    authApi.refreshAuthSession.mockReturnValue(
      new Promise((resolve) => {
        resolveRefresh = resolve;
      }),
    );
    window.history.replaceState({}, "", "/app");
    render(<App />);

    expect(
      screen.getByText(/restoring your secure session/i),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: /good (morning|afternoon|evening)/i }),
    ).not.toBeInTheDocument();
    resolveRefresh(session);
    expect(
      await screen.findByRole("heading", {
        name: /good (morning|afternoon|evening), test/i,
      }),
    ).toBeInTheDocument();
  });

  it("redirects an unauthenticated user away from workspace routes", async () => {
    window.history.replaceState({}, "", "/app/settings");
    render(<App />);
    expect(
      await screen.findByRole("heading", { name: "Sign in to your workspace" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: "Settings" }),
    ).not.toBeInTheDocument();
  });

  it("validates login fields and signs in with the API", async () => {
    const user = userEvent.setup();
    window.history.replaceState({}, "", "/login");
    render(<App />);
    await screen.findByRole("heading", { name: "Sign in to your workspace" });

    await user.click(screen.getByRole("button", { name: "Sign in" }));
    expect(authApi.loginAccount).not.toHaveBeenCalled();
    await user.type(
      screen.getByLabelText("Email address"),
      "person@example.com",
    );
    await user.type(screen.getByLabelText("Password"), "synthetic-passphrase");
    await user.click(screen.getByRole("button", { name: "Sign in" }));

    expect(
      await screen.findByRole("heading", {
        name: /good (morning|afternoon|evening), test/i,
      }),
    ).toBeInTheDocument();
    expect(authApi.loginAccount).toHaveBeenCalledWith({
      email: "person@example.com",
      password: "synthetic-passphrase",
    });
  });

  it("validates registration confirmation and reports successful registration", async () => {
    const user = userEvent.setup();
    window.history.replaceState({}, "", "/register");
    render(<App />);
    await screen.findByRole("heading", { name: "Create your account" });
    await user.type(screen.getByLabelText("Full name"), "Test Person");
    await user.type(
      screen.getByLabelText("Email address"),
      "person@example.com",
    );
    await user.type(
      screen.getByLabelText("Password", { selector: "input" }),
      "synthetic-passphrase",
    );
    await user.type(
      screen.getByLabelText("Confirm password"),
      "different-passphrase",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Passwords do not match",
    );
    expect(authApi.registerAccount).not.toHaveBeenCalled();

    await user.clear(screen.getByLabelText("Confirm password"));
    await user.type(
      screen.getByLabelText("Confirm password"),
      "synthetic-passphrase",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));
    expect(
      await screen.findByRole("heading", { name: "Sign in to your workspace" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("status")).toHaveTextContent(
      "Your account is ready",
    );
    expect(authApi.registerAccount).toHaveBeenCalledWith({
      full_name: "Test Person",
      email: "person@example.com",
      password: "synthetic-passphrase",
    });
  });

  it("shows authentication API errors without exposing protected content", async () => {
    const user = userEvent.setup();
    authApi.loginAccount.mockRejectedValue({
      isAxiosError: true,
      response: {
        status: 401,
        data: { detail: "Invalid email or password." },
      },
    });
    window.history.replaceState({}, "", "/login");
    render(<App />);
    await screen.findByRole("heading", { name: "Sign in to your workspace" });
    await user.type(
      screen.getByLabelText("Email address"),
      "person@example.com",
    );
    await user.type(screen.getByLabelText("Password"), "synthetic-passphrase");
    await user.click(screen.getByRole("button", { name: "Sign in" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Invalid email or password.",
    );
    expect(
      screen.queryByRole("heading", { name: /good (morning|afternoon|evening)/i }),
    ).not.toBeInTheDocument();
  });

  it("restores a session and logs out through the API", async () => {
    authApi.refreshAuthSession.mockResolvedValue(session);
    window.history.replaceState({}, "", "/app");
    const user = userEvent.setup();
    render(<App />);
    expect(
      await screen.findByRole("heading", {
        name: /good (morning|afternoon|evening), test/i,
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("person@example.com")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Open profile menu" }));
    await user.click(screen.getByRole("button", { name: "Sign out" }));
    expect(
      await screen.findByRole("heading", { name: "Sign in to your workspace" }),
    ).toBeInTheDocument();
    expect(authApi.logoutAccount).toHaveBeenCalledOnce();
  });

  it("saves the current profile through the protected API", async () => {
    authApi.refreshAuthSession.mockResolvedValue(session);
    window.history.replaceState({}, "", "/app/settings");
    const user = userEvent.setup();
    render(<App />);
    await screen.findByRole("heading", { name: "Settings" });
    const nameInput = screen.getByLabelText("Full name");
    await user.clear(nameInput);
    await user.type(nameInput, "Updated Person");
    await user.click(screen.getByRole("button", { name: "Save profile" }));
    await waitFor(() =>
      expect(authApi.updateProfile).toHaveBeenCalledWith("Updated Person"),
    );
    await waitFor(() =>
      expect(screen.getAllByText("Updated Person").length).toBeGreaterThan(0),
    );
  });
});
