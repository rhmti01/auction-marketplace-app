import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import { ACCOUNTS_ENDPOINTS, MOCK_CSRF_TOKEN, MOCK_SAFE_USER } from "@/mocks";

describe("S1-PB04-FE-02 PasswordChangeForm (OP-ACC-07)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("submits valid password change to OP-ACC-07 with X-CSRFToken and resets form", async () => {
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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_07.path && init?.method === "POST") {
        return new Response(
          JSON.stringify({ data: { password_changed: true }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("گذرواژه فعلی")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("گذرواژه فعلی"), "StrongPassword!94");
    await user.type(screen.getByLabelText("گذرواژه جدید"), "NewStrongPassword!99");
    await user.type(screen.getByLabelText("تکرار گذرواژه جدید"), "NewStrongPassword!99");

    await user.click(screen.getByRole("button", { name: "تغییر گذرواژه" }));

    await waitFor(() => {
      expect(screen.getByRole("status")).toHaveTextContent("گذرواژه با موفقیت تغییر یافت.");
    });

    expect(screen.getByLabelText("گذرواژه فعلی")).toHaveValue("");
    expect(screen.getByLabelText("گذرواژه جدید")).toHaveValue("");
    expect(screen.getByLabelText("تکرار گذرواژه جدید")).toHaveValue("");

    const pwdCall = fetchMock.mock.calls.find(
      ([url, init]) => url === ACCOUNTS_ENDPOINTS.OP_ACC_07.path && init?.method === "POST",
    );
    expect(pwdCall).toBeDefined();
    const headers = new Headers(pwdCall?.[1]?.headers);
    expect(headers.get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("maps 400 FIELD_INVALID server errors onto password fields", async () => {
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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_07.path && init?.method === "POST") {
        return new Response(
          JSON.stringify({
            data: null,
            error: { code: "FIELD_INVALID", message: "لطفاً خطاهای فرم را بررسی کنید." },
            field_errors: {
              current_password: [{ message: "گذرواژه فعلی نادرست است.", code: "invalid" }],
              new_password: [{ message: "گذرواژه جدید بیش از حد رایج است.", code: "common" }],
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
      expect(screen.getByLabelText("گذرواژه فعلی")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("گذرواژه فعلی"), "WrongPass!94");
    await user.type(screen.getByLabelText("گذرواژه جدید"), "password123");
    await user.type(screen.getByLabelText("تکرار گذرواژه جدید"), "password123");
    await user.click(screen.getByRole("button", { name: "تغییر گذرواژه" }));

    await waitFor(() => {
      expect(screen.getByText("گذرواژه فعلی نادرست است.")).toBeInTheDocument();
      expect(screen.getByText("گذرواژه جدید بیش از حد رایج است.")).toBeInTheDocument();
    });
  });

  it("disables submit button while isSubmitting is true", async () => {
    const user = userEvent.setup();
    let resolveSubmit!: (value: Response) => void;
    const pendingSubmit = new Promise<Response>((resolve) => {
      resolveSubmit = resolve;
    });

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
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_05.path) {
        return new Response(
          JSON.stringify({ data: MOCK_SAFE_USER, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === ACCOUNTS_ENDPOINTS.OP_ACC_07.path && init?.method === "POST") {
        return pendingSubmit;
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText("گذرواژه فعلی")).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText("گذرواژه فعلی"), "StrongPassword!94");
    await user.type(screen.getByLabelText("گذرواژه جدید"), "NewStrongPassword!99");
    await user.type(screen.getByLabelText("تکرار گذرواژه جدید"), "NewStrongPassword!99");
    await user.click(screen.getByRole("button", { name: "تغییر گذرواژه" }));

    await waitFor(() => {
      expect(screen.getByRole("button", { name: "در حال تغییر گذرواژه..." })).toBeDisabled();
    });

    resolveSubmit(
      new Response(JSON.stringify({ data: { password_changed: true }, meta: null, error: null }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }),
    );

    await waitFor(() => {
      expect(screen.getByRole("status")).toHaveTextContent("گذرواژه با موفقیت تغییر یافت.");
    });
  });
});
