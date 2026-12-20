import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { useAuth } from "@/app/auth-context";
import { AuthProvider } from "@/app/AuthProvider";
import { appRoutes } from "@/app/router";
import { requestJson } from "@/lib/http";
import { ACCOUNTS_ENDPOINTS, MOCK_CSRF_TOKEN, MOCK_SAFE_USER } from "@/mocks";

function ProtectedMutationHarness() {
  const { status } = useAuth();
  const handleAction = async () => {
    try {
      await requestJson("/api/v1/auth/me/", {
        method: "PATCH",
        body: JSON.stringify({ first_name: "سارا", last_name: "احمدی" }),
      });
    } catch {
      // خطای 401 AUTH_REQUIRED باید نشست را پاک و به /login هدایت کند بدون بازپخش درخواست
    }
  };
  return (
    <div>
      <span data-testid="auth-status">{status}</span>
      <button type="button" onClick={handleAction}>
        ذخیره تغییرات
      </button>
    </div>
  );
}

describe("S1-PB02-FE-01 AuthProvider & Route Guards", () => {
  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("bootstraps session via OP-ACC-01 with credentials: include", async () => {
    const fetchMock = vi.fn<typeof globalThis.fetch>().mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          data: { authenticated: true, user: MOCK_SAFE_USER },
          meta: null,
          error: null,
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      ),
    );
    vi.stubGlobal("fetch", fetchMock);

    function Consumer() {
      const { status, user } = useAuth();
      return (
        <div>
          <span data-testid="status">{status}</span>
          <span data-testid="email">{user?.email ?? "none"}</span>
        </div>
      );
    }

    render(
      <AuthProvider>
        <Consumer />
      </AuthProvider>,
    );

    await waitFor(() => {
      expect(screen.getByTestId("status")).toHaveTextContent("authenticated");
      expect(screen.getByTestId("email")).toHaveTextContent(MOCK_SAFE_USER.email);
    });

    expect(fetchMock).toHaveBeenCalledWith(
      ACCOUNTS_ENDPOINTS.OP_ACC_01.path,
      expect.objectContaining({ credentials: "include" }),
    );
  });

  it("ProtectedRoute redirects guest to /login on /profile", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>().mockResolvedValue(
        new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      ),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });
  });

  it("GuestOnlyRoute redirects authenticated user from /login to /", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>().mockResolvedValue(
        new Response(
          JSON.stringify({
            data: { authenticated: true, user: MOCK_SAFE_USER },
            meta: null,
            error: null,
          }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      ),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/login"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن" }),
      ).toBeInTheDocument();
    });
  });

  it("clears session and redirects on 401 AUTH_REQUIRED without replaying blocked mutation", async () => {
    const user = userEvent.setup();
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;

    const fetchMock = vi
      .fn<typeof globalThis.fetch>()
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            data: { authenticated: true, user: MOCK_SAFE_USER },
            meta: null,
            error: null,
          }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            data: null,
            error: { code: "AUTH_REQUIRED", message: "نشست منقضی شده است." },
            field_errors: {},
          }),
          { status: 401, headers: { "Content-Type": "application/json" } },
        ),
      );
    vi.stubGlobal("fetch", fetchMock);

    render(
      <AuthProvider>
        <ProtectedMutationHarness />
      </AuthProvider>,
    );

    await waitFor(() => {
      expect(screen.getByTestId("auth-status")).toHaveTextContent("authenticated");
    });

    await user.click(screen.getByRole("button", { name: "ذخیره تغییرات" }));

    await waitFor(() => {
      expect(screen.getByTestId("auth-status")).toHaveTextContent("guest");
    });

    // فقط ۲ فراخوانی (OP-ACC-01 + PATCH) بدون هیچ بازپخش خودکار
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });
});
