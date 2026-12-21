import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import { ACCOUNTS_ENDPOINTS, MOCK_CSRF_TOKEN, MOCK_SAFE_USER } from "@/mocks";

describe("S1-PB03-FE-01 Logout Action (ACC-P05)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("hides logout button for guest users", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>().mockResolvedValue(
        new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      ),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن" }),
      ).toBeInTheDocument();
    });

    expect(screen.queryByRole("button", { name: "خروج" })).not.toBeInTheDocument();
  });

  it("posts to OP-ACC-04 with X-CSRFToken, clears AuthProvider, and redirects /profile to /login", async () => {
    const user = userEvent.setup();
    const fetchMock = vi.fn<typeof globalThis.fetch>(async (input) => {
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
        return new Response(
          JSON.stringify({
            data: { authenticated: true, user: MOCK_SAFE_USER },
            meta: null,
            error: null,
          }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_04.path) {
        return new Response(
          JSON.stringify({ data: { logged_out: true }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("heading", { level: 1, name: "پروفایل کاربری" })).toBeInTheDocument();
    });

    const header = screen.getByRole("banner");
    const logoutButton = within(header).getByRole("button", { name: "خروج" });
    await user.click(logoutButton);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });

    expect(screen.queryByRole("button", { name: "خروج" })).not.toBeInTheDocument();

    const logoutCall = fetchMock.mock.calls.find(
      ([url, init]) => url === ACCOUNTS_ENDPOINTS.OP_ACC_04.path && init?.method === "POST",
    );
    expect(logoutCall).toBeDefined();
    const headers = new Headers(logoutCall?.[1]?.headers);
    expect(headers.get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("supports logout from mobile navigation and disables button while pending", async () => {
    const user = userEvent.setup();
    let resolveLogout!: (value: Response) => void;
    const pendingLogout = new Promise<Response>((resolve) => {
      resolveLogout = resolve;
    });

    const fetchMock = vi.fn<typeof globalThis.fetch>(async (input) => {
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
        return new Response(
          JSON.stringify({
            data: { authenticated: true, user: MOCK_SAFE_USER },
            meta: null,
            error: null,
          }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_04.path) {
        return pendingLogout;
      }
      return new Response(
        JSON.stringify({
          data: [],
          meta: { page: 1, page_size: 12, total_items: 0, total_pages: 0 },
          error: null,
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("button", { name: "خروج" })).toBeInTheDocument();
    });

    await user.click(screen.getByRole("button", { name: "باز کردن منوی ناوبری" }));
    const mobileNav = screen.getByRole("navigation", { name: "ناوبری موبایل" });
    await user.click(within(mobileNav).getByRole("button", { name: "خروج" }));

    await waitFor(() => {
      const pendingButtons = screen.getAllByRole("button", { name: "در حال خروج..." });
      expect(pendingButtons.length).toBeGreaterThan(0);
      for (const btn of pendingButtons) {
        expect(btn).toBeDisabled();
      }
    });

    resolveLogout(
      new Response(JSON.stringify({ data: { logged_out: true }, meta: null, error: null }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }),
    );

    await waitFor(() => {
      expect(screen.queryByRole("navigation", { name: "ناوبری موبایل" })).not.toBeInTheDocument();
      expect(screen.queryByRole("button", { name: "خروج" })).not.toBeInTheDocument();
    });
  });
});
