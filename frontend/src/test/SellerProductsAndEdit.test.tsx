import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import {
  ACCOUNTS_ENDPOINTS,
  CATALOG_ENDPOINTS,
  createCatalogMockFetch,
  createInitialCatalogMockState,
  MOCK_CSRF_TOKEN,
  MOCK_SAFE_USER,
} from "@/mocks";

function createUserFetch(userId: number, emptyProducts = false) {
  const state = createInitialCatalogMockState(userId);
  if (emptyProducts) {
    state.products = [];
  }
  const catalogFetch = createCatalogMockFetch(state);
  const authUser = { ...MOCK_SAFE_USER, id: userId };

  return vi.fn<typeof globalThis.fetch>(async (input, init) => {
    const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
    if (url === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
      return new Response(
        JSON.stringify({
          data: { authenticated: true, user: authUser },
          meta: null,
          error: null,
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    }
    return catalogFetch(input, init);
  });
}

describe("S2-PB07-FE-01 MyProductsPage (CAT-P05) & EditProductPage (CAT-P04)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
    vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:http://localhost/mock-edit-preview");
    vi.spyOn(URL, "revokeObjectURL").mockImplementation(() => {});
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("redirects guest users from /seller/products and /products/101/edit to /login", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>().mockResolvedValue(
        new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      ),
    );

    const listRouter = createMemoryRouter(appRoutes, { initialEntries: ["/seller/products"] });
    const { unmount } = render(<App router={listRouter} />);
    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });
    unmount();

    const editRouter = createMemoryRouter(appRoutes, { initialEntries: ["/products/101/edit"] });
    render(<App router={editRouter} />);
    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });
  });

  it("renders owner products in CAT-P05 without delete button (DEC-06) and handles empty state", async () => {
    vi.stubGlobal("fetch", createUserFetch(12, false));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/seller/products"] });
    const { unmount } = render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
    });
    expect(screen.getByText("کیبورد مکانیکی بی‌سیم")).toBeInTheDocument();
    expect(screen.queryByText("ساعت رومیزی برنجی قاجاری")).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: /حذف/i })).not.toBeInTheDocument();
    unmount();

    vi.stubGlobal("fetch", createUserFetch(12, true));
    const emptyRouter = createMemoryRouter(appRoutes, { initialEntries: ["/seller/products"] });
    render(<App router={emptyRouter} />);

    await waitFor(() => {
      expect(screen.getByText("شما هنوز کالایی ثبت نکرده‌اید")).toBeInTheDocument();
    });
    expect(screen.getByRole("link", { name: /ثبت کالای جدید/i })).toHaveAttribute(
      "href",
      "/products/new",
    );
  });

  it("renders PERMISSION_DENIED for non-owner and RESOURCE_NOT_FOUND for missing product in CAT-P04", async () => {
    vi.stubGlobal("fetch", createUserFetch(12));

    const nonOwnerRouter = createMemoryRouter(appRoutes, {
      initialEntries: ["/products/102/edit"],
    });
    const { unmount } = render(<App router={nonOwnerRouter} />);

    await waitFor(() => {
      expect(screen.getByText("شما اجازه ویرایش این کالا را ندارید.")).toBeInTheDocument();
    });
    expect(screen.queryByRole("button", { name: "ذخیره تغییرات" })).not.toBeInTheDocument();
    unmount();

    const missingRouter = createMemoryRouter(appRoutes, {
      initialEntries: ["/products/9999/edit"],
    });
    render(<App router={missingRouter} />);

    await waitFor(() => {
      expect(screen.getByText("کالای درخواستی یافت نشد.")).toBeInTheDocument();
    });
  });

  it("submits valid edits via OP-CAT-06 PATCH with X-CSRFToken and redirects to /seller/products", async () => {
    const user = userEvent.setup();
    const fetchMock = createUserFetch(12);
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/101/edit"] });
    render(<App router={router} />);

    const titleInput = await screen.findByLabelText(/عنوان کالا/i);
    expect(titleInput).toHaveValue("دوربین آنالوگ کانن AE-1 تمیز");
    expect(screen.queryByRole("button", { name: "حذف کالا" })).not.toBeInTheDocument();

    await user.clear(titleInput);
    await user.type(titleInput, "دوربین کانن AE-1 کلکسیونی");

    await user.click(screen.getByRole("button", { name: "ذخیره تغییرات" }));

    await waitFor(() => {
      expect(router.state.location.pathname).toBe("/seller/products");
    });

    const patchCall = fetchMock.mock.calls.find(
      ([input, init]) =>
        input === CATALOG_ENDPOINTS.OP_CAT_06.path.replace("{product_id}", "101") &&
        init?.method === "PATCH",
    );
    expect(patchCall).toBeDefined();
    expect(new Headers(patchCall![1]!.headers).get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
  });

  it("visually disables all 3 server-locked fields when edit_locks are active", async () => {
    vi.stubGlobal("fetch", createUserFetch(24));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/102/edit"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByLabelText(/عنوان کالا/i)).toHaveValue("ساعت رومیزی برنجی قاجاری");
    });

    expect(
      screen.getByText(/برخی فیلدها به دلیل ثبت سفارش، ثبت پیشنهاد یا شروع مزایده قفل شده‌اند/i),
    ).toBeInTheDocument();

    const priceInput = screen.getByLabelText(/قیمت \(تومان\)/i);
    expect(priceInput).toBeDisabled();
    expect(priceInput).toHaveAttribute("readonly");

    const radios = container.querySelectorAll('input[name="sale_type"]');
    expect(radios.length).toBe(2);
    radios.forEach((radio) => {
      expect(radio).toBeDisabled();
    });

    expect(
      screen.getByText("زمان‌بندی مزایده پس از شروع مزایده یا ثبت پیشنهاد قابل تغییر نیست."),
    ).toBeInTheDocument();
  });

  it("displays 409 CONCURRENT_CONFLICT error banner cleanly on save conflict", async () => {
    const user = userEvent.setup();
    const baseFetch = createUserFetch(12);
    const conflictFetch = vi.fn<typeof globalThis.fetch>(async (input, init) => {
      if (
        input === CATALOG_ENDPOINTS.OP_CAT_06.path.replace("{product_id}", "101") &&
        init?.method === "PATCH"
      ) {
        return new Response(
          JSON.stringify({
            data: null,
            error: {
              code: "CONCURRENT_CONFLICT",
              message: "تعارض همزمانی: سفارش یا مزایده‌ای روی این کالا ثبت شده است.",
            },
            field_errors: {},
          }),
          { status: 409, headers: { "Content-Type": "application/json" } },
        );
      }
      return baseFetch(input, init);
    });
    vi.stubGlobal("fetch", conflictFetch);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/101/edit"] });
    render(<App router={router} />);

    await screen.findByLabelText(/عنوان کالا/i);
    await user.click(screen.getByRole("button", { name: "ذخیره تغییرات" }));

    await waitFor(() => {
      expect(
        screen.getByText("تعارض همزمانی: سفارش یا مزایده‌ای روی این کالا ثبت شده است."),
      ).toBeInTheDocument();
    });
  });
});
