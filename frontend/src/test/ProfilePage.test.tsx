import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import { ACCOUNTS_ENDPOINTS, MOCK_CSRF_TOKEN, MOCK_SAFE_USER } from "@/mocks";

describe("S1-PB04-FE-01 ProfilePage (ACC-P03, ACC-P04)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("redirects unauthenticated guest users from /profile to /login", async () => {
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

  it("loads OP-ACC-05 SafeUser, keeps email/phone disabled and read-only, and never exposes username/is_staff/is_active", async () => {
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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.queryByText("در حال بارگذاری اطلاعات پروفایل...")).not.toBeInTheDocument();
      expect(screen.getByLabelText("نام")).toHaveValue(MOCK_SAFE_USER.first_name);
    });

    expect(screen.getByLabelText("نام خانوادگی")).toHaveValue(MOCK_SAFE_USER.last_name);
    const emailInput = screen.getByLabelText("ایمیل");
    const phoneInput = screen.getByLabelText("شماره موبایل");
    expect(emailInput).toHaveValue(MOCK_SAFE_USER.email);
    expect(emailInput).toHaveAttribute("readonly");
    expect(emailInput).toBeDisabled();
    expect(emailInput).toHaveAttribute("tabindex", "-1");
    expect(phoneInput).toHaveValue(MOCK_SAFE_USER.phone_number);
    expect(phoneInput).toHaveAttribute("readonly");
    expect(phoneInput).toBeDisabled();
    expect(phoneInput).toHaveAttribute("tabindex", "-1");

    expect(screen.queryByText(/username/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/is_staff/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/is_active/i)).not.toBeInTheDocument();
  });

  it("submits only first_name and last_name via OP-ACC-06 PATCH with X-CSRFToken", async () => {
    const user = userEvent.setup();
    const updatedUser = { ...MOCK_SAFE_USER, first_name: "نگین", last_name: "کریمی" };

    const fetchMock = vi.fn<typeof globalThis.fetch>(async (input, init) => {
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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path && (!init?.method || init.method === "GET")) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_06.path && init?.method === "PATCH") {
        return new Response(
          JSON.stringify({ data: updatedUser, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.queryByText("در حال بارگذاری اطلاعات پروفایل...")).not.toBeInTheDocument();
      expect(screen.getByLabelText("نام")).toHaveValue(MOCK_SAFE_USER.first_name);
    });

    const firstNameInput = screen.getByLabelText("نام");
    const lastNameInput = screen.getByLabelText("نام خانوادگی");
    await user.clear(firstNameInput);
    await user.type(firstNameInput, "نگین");
    await user.clear(lastNameInput);
    await user.type(lastNameInput, "کریمی");

    await user.click(screen.getByRole("button", { name: "ذخیره تغییرات" }));

    await waitFor(() => {
      expect(screen.getByRole("status")).toHaveTextContent(
        "اطلاعات پروفایل با موفقیت به‌روزرسانی شد.",
      );
    });

    const patchCall = fetchMock.mock.calls.find(
      ([url, init]) => url === ACCOUNTS_ENDPOINTS.OP_ACC_06.path && init?.method === "PATCH",
    );
    expect(patchCall).toBeDefined();
    const sentBody = JSON.parse(String(patchCall?.[1]?.body)) as Record<string, unknown>;
    expect(sentBody).toEqual({ first_name: "نگین", last_name: "کریمی" });
    expect(sentBody).not.toHaveProperty("email");
    expect(sentBody).not.toHaveProperty("phone_number");
    expect(sentBody).not.toHaveProperty("username");
    expect(sentBody).not.toHaveProperty("is_staff");
    expect(sentBody).not.toHaveProperty("is_active");

    const headers = new Headers(patchCall?.[1]?.headers);
    expect(headers.get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("maps 400 FIELD_INVALID errors onto profile form fields", async () => {
    const user = userEvent.setup();
    const fetchMock = vi.fn<typeof globalThis.fetch>(async (input, init) => {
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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path && (!init?.method || init.method === "GET")) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_06.path && init?.method === "PATCH") {
        return new Response(
          JSON.stringify({
            data: null,
            error: { code: "FIELD_INVALID", message: "لطفاً خطاهای فرم را اصلاح کنید." },
            field_errors: {
              first_name: [{ message: "نام نامعتبر است.", code: "invalid" }],
            },
          }),
          { status: 400, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.queryByText("در حال بارگذاری اطلاعات پروفایل...")).not.toBeInTheDocument();
      expect(screen.getByLabelText("نام")).toHaveValue(MOCK_SAFE_USER.first_name);
    });

    await user.click(screen.getByRole("button", { name: "ذخیره تغییرات" }));

    await waitFor(() => {
      expect(screen.getByText("نام نامعتبر است.")).toBeInTheDocument();
    });
  });
});
