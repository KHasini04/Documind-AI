import { describe, expect, it, vi } from "vitest";
import {
  api,
  extractDocumentIntelligence,
  getApiHealth,
  refreshAuthSession,
  requestPasswordReset,
  resetPassword,
} from "./api";

describe("API health client", () => {
  it("reads the versioned API health endpoint", async () => {
    const get = vi
      .spyOn(api, "get")
      .mockResolvedValue({ data: { status: "ok" } } as never);
    await expect(getApiHealth()).resolves.toEqual({ status: "ok" });
    expect(get).toHaveBeenCalledWith("/health");
    get.mockRestore();
  });
});

describe("auth session refresh client", () => {
  it("shares one in-flight refresh request", async () => {
    const session = {
      access_token: "synthetic-test-token",
      token_type: "bearer" as const,
      expires_in: 900,
      user: {
        id: "synthetic-user",
        email: "synthetic@example.test",
        full_name: "Synthetic User",
        is_verified: false,
        created_at: "2026-11-13T00:00:00Z",
      },
    };
    const post = vi
      .spyOn(api, "post")
      .mockResolvedValue({ data: session } as never);

    const [first, second] = await Promise.all([
      refreshAuthSession(),
      refreshAuthSession(),
    ]);

    expect(first).toEqual(session);
    expect(second).toEqual(session);
    expect(post).toHaveBeenCalledOnce();
    post.mockRestore();
  });
});

it("sends recovery secrets only in POST bodies", async () => {
  const post = vi
    .spyOn(api, "post")
    .mockResolvedValue({ data: { message: "accepted" } });
  await requestPasswordReset("person@example.com");
  await resetPassword("synthetic-token", "synthetic-password");
  expect(post).toHaveBeenNthCalledWith(1, "/auth/forgot-password", {
    email: "person@example.com",
  });
  expect(post).toHaveBeenNthCalledWith(2, "/auth/reset-password", {
    token: "synthetic-token",
    password: "synthetic-password",
  });
  post.mockRestore();
});

it("uses an extended timeout for document intelligence extraction", async () => {
  const post = vi.spyOn(api, "post").mockResolvedValue({
    data: { document_id: "doc-1", items: [], total: 0 },
  } as never);
  await extractDocumentIntelligence("doc-1");
  expect(post).toHaveBeenCalledWith(
    "/documents/doc-1/intelligence/extract",
    undefined,
    { timeout: 120000 },
  );
  post.mockRestore();
});
