import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import {
  ACCOUNTS_ENDPOINTS,
  createAccountsMockFetch,
  MOCK_CSRF_TOKEN,
  MOCK_SAFE_USER,
} from "@/mocks";

describe("S1-PB02-FE-02 LoginPage (ACC-P02)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("logs in via OP-ACC-03, updates AuthProvider, and navigates to /", async () => {
    const user = userEvent.setup();
    const mockFetch = createAccountsMockFetch();
    const fetchSpy = vi.fn(mockFetch);
    vi.stubGlobal("fetch", fetchSpy);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/login"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("ایمیل یا شماره موبایل")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("ایمیل یا شماره موبایل"), MOCK_SAFE_USER.phone_number);
    await user.type(screen.getByLabelText("گذرواژه"), "StrongPassword!94");
    await user.click(screen.getByRole("button", { name: "ورود" }));

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن" }),
      ).toBeInTheDocument();
    });

    const postCall = fetchSpy.mock.calls.find(
      ([url, init]) => url === ACCOUNTS_ENDPOINTS.OP_ACC_03.path && init?.method === "POST",
    );
    expect(postCall).toBeDefined();
    const headers = new Headers(postCall?.[1]?.headers);
    expect(headers.get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("displays neutral AUTH_INVALID banner without leaking account existence", async () => {
    const user = userEvent.setup();
    const mockFetch = createAccountsMockFetch();
    vi.stubGlobal("fetch", vi.fn(mockFetch));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/login"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("ایمیل یا شماره موبایل")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("ایمیل یا شماره موبایل"), "unknown@example.com");
    await user.type(screen.getByLabelText("گذرواژه"), "WrongPassword!99");
    await user.click(screen.getByRole("button", { name: "ورود" }));

    await waitFor(() => {
      expect(screen.getByRole("alert")).toHaveTextContent(
        "ایمیل/شماره موبایل یا گذرواژه نامعتبر است.",
      );
    });
  });

  it("disables submit button while isSubmitting is true", async () => {
    const user = userEvent.setup();
    let resolveLogin!: (value: Response) => void;
    const pendingLogin = new Promise<Response>((resolve) => {
      resolveLogin = resolve;
    });

    const fetchMock = vi.fn<typeof globalThis.fetch>(async (input) => {
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
        return new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return pendingLogin;
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/login"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("ایمیل یا شماره موبایل")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("ایمیل یا شماره موبایل"), MOCK_SAFE_USER.email);
    await user.type(screen.getByLabelText("گذرواژه"), "StrongPassword!94");

    const submitButton = screen.getByRole("button", { name: "ورود" });
    await user.click(submitButton);

    await waitFor(() => {
      const loadingButton = screen.getByRole("button", { name: "در حال ورود..." });
      expect(loadingButton).toBeDisabled();
    });

    resolveLogin(
      new Response(JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }),
    );

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن" }),
      ).toBeInTheDocument();
    });
  });

  it("shows registration success message when redirected from /register", async () => {
    const mockFetch = createAccountsMockFetch();
    vi.stubGlobal("fetch", vi.fn(mockFetch));

    const router = createMemoryRouter(appRoutes, {
      initialEntries: [{ pathname: "/login", state: { registered: true } }],
    });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("status")).toHaveTextContent(
        "ثبت‌نام با موفقیت انجام شد. اکنون می‌توانید وارد حساب کاربری خود شوید.",
      );
    });
  });
});
