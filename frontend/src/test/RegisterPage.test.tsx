import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter, RouterProvider } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { appRoutes } from "@/app/router";
import {
  ACCOUNTS_ENDPOINTS,
  createAccountsMockFetch,
  MOCK_CSRF_TOKEN,
  MOCK_SAFE_USER,
} from "@/mocks";

describe("S1-PB01-FE-01 RegisterPage (ACC-P01)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("submits valid registration with X-CSRFToken and redirects to /login (DEC-02)", async () => {
    const user = userEvent.setup();
    const mockFetch = createAccountsMockFetch();
    const fetchSpy = vi.fn(mockFetch);
    vi.stubGlobal("fetch", fetchSpy);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/register"] });
    render(<RouterProvider router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("نام")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("نام"), "علی");
    await user.type(screen.getByLabelText("نام خانوادگی"), "رضایی");
    await user.type(screen.getByLabelText("ایمیل"), "Ali.Rezaei@Example.com");
    await user.type(screen.getByLabelText("شماره موبایل (۱۱ رقم)"), "09120001122");
    await user.type(screen.getByLabelText("گذرواژه"), "StrongPassword!99");
    await user.type(screen.getByLabelText("تکرار گذرواژه"), "StrongPassword!99");

    await user.click(screen.getByRole("button", { name: "ثبت‌نام" }));

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });

    const postCall = fetchSpy.mock.calls.find(
      ([url, init]) =>
        url === ACCOUNTS_ENDPOINTS.OP_ACC_02.path && init?.method === "POST",
    );
    expect(postCall).toBeDefined();
    const headers = new Headers(postCall?.[1]?.headers);
    expect(headers.get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("maps 409 CONCURRENT_CONFLICT duplicate email/phone onto corresponding form fields", async () => {
    const user = userEvent.setup();
    const mockFetch = createAccountsMockFetch();
    vi.stubGlobal("fetch", vi.fn(mockFetch));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/register"] });
    render(<RouterProvider router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("ایمیل")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("نام"), "سارا");
    await user.type(screen.getByLabelText("نام خانوادگی"), "احمدی");
    await user.type(screen.getByLabelText("ایمیل"), MOCK_SAFE_USER.email);
    await user.type(screen.getByLabelText("شماره موبایل (۱۱ رقم)"), MOCK_SAFE_USER.phone_number);
    await user.type(screen.getByLabelText("گذرواژه"), "StrongPassword!99");
    await user.type(screen.getByLabelText("تکرار گذرواژه"), "StrongPassword!99");

    await user.click(screen.getByRole("button", { name: "ثبت‌نام" }));

    await waitFor(() => {
      expect(
        screen.getByText("کاربری با این ایمیل قبلاً ثبت‌نام کرده است."),
      ).toBeInTheDocument();
      expect(
        screen.getByText("کاربری با این شماره موبایل قبلاً ثبت‌نام کرده است."),
      ).toBeInTheDocument();
    });
  });

  it("maps 400 FIELD_INVALID server errors onto matching fields", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof globalThis.fetch>()
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            data: null,
            error: { code: "FIELD_INVALID", message: "لطفاً خطاهای فرم را اصلاح کنید." },
            field_errors: {
              email: [{ message: "فرمت ایمیل در سرور تایید نشد.", code: "invalid" }],
            },
          }),
          { status: 400, headers: { "Content-Type": "application/json" } },
        ),
      );
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/register"] });
    render(<RouterProvider router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("ایمیل")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("نام"), "علی");
    await user.type(screen.getByLabelText("نام خانوادگی"), "رضایی");
    await user.type(screen.getByLabelText("ایمیل"), "bad@example.com");
    await user.type(screen.getByLabelText("شماره موبایل (۱۱ رقم)"), "09120001122");
    await user.type(screen.getByLabelText("گذرواژه"), "StrongPassword!99");
    await user.type(screen.getByLabelText("تکرار گذرواژه"), "StrongPassword!99");

    await user.click(screen.getByRole("button", { name: "ثبت‌نام" }));

    await waitFor(() => {
      expect(screen.getByText("فرمت ایمیل در سرور تایید نشد.")).toBeInTheDocument();
    });
  });

  it("redirects already-authenticated users away from /register", async () => {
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

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/register"] });
    render(<RouterProvider router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "زیرساخت فرانت‌اند آماده است" }),
      ).toBeInTheDocument();
    });
  });
});
