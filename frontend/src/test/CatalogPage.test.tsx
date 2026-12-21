import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import {
  ACCOUNTS_ENDPOINTS,
  CATALOG_ENDPOINTS,
  createCatalogMockFetch,
  createInitialCatalogMockState,
  MOCK_CATEGORIES,
} from "@/mocks";

function createGuestCatalogFetch(catalogFetch = createCatalogMockFetch(createInitialCatalogMockState(null))) {
  return vi.fn<typeof globalThis.fetch>(async (input, init) => {
    const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
    if (url === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
      return new Response(
        JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    }
    return catalogFetch(input, init);
  });
}

describe("S2-PB08-FE-01 CatalogPage (CAT-P01, CAT-P07)", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("shows loading skeleton and then renders DIRECT and AUCTION cards on / without seller PII", async () => {
    let resolveProducts!: (res: Response) => void;
    const pendingProducts = new Promise<Response>((resolve) => {
      resolveProducts = resolve;
    });

    const baseFetch = createGuestCatalogFetch();
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>(async (input, init) => {
        const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
        if (url.startsWith(`${CATALOG_ENDPOINTS.OP_CAT_02.path}?`)) {
          return pendingProducts;
        }
        return baseFetch(input, init);
      }),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products"] });
    render(<App router={router} />);

    expect(screen.getByRole("status", { name: "در حال بارگذاری کالاها" })).toBeInTheDocument();

    const realResponse = await baseFetch(`${CATALOG_ENDPOINTS.OP_CAT_02.path}?page=1&page_size=12`);
    resolveProducts(realResponse);

    await waitFor(() => {
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
    });

    expect(screen.getByText("ساعت رومیزی برنجی قاجاری")).toBeInTheDocument();
    expect(screen.queryByText("کیبورد مکانیکی بی‌سیم")).not.toBeInTheDocument();
    expect(screen.getAllByText("فروش مستقیم").length).toBeGreaterThanOrEqual(1);
    expect(screen.getByText("مزایده آنلاین")).toBeInTheDocument();
    expect(screen.getAllByText("قیمت ثابت").length).toBeGreaterThanOrEqual(1);
    expect(screen.getByText("قیمت پایه")).toBeInTheDocument();
    const directLinks = screen.getAllByRole("link", { name: "مشاهده و ثبت سفارش" });
    expect(directLinks.some((link) => link.getAttribute("href") === "/products/101")).toBe(true);
    expect(screen.getByRole("link", { name: "مشاهده و پیشنهاد مزایده" })).toHaveAttribute(
      "href",
      "/products/102",
    );
    expect(within(screen.getByRole("main")).queryByText(/فروشنده/i)).not.toBeInTheDocument();
  });

  it("syncs combined title search and category slug filter with URL searchParams (AC-09)", async () => {
    const user = userEvent.setup();
    vi.stubGlobal("fetch", createGuestCatalogFetch());

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
    });

    const camerasCategory = MOCK_CATEGORIES[0]!;
    await user.type(screen.getByLabelText("جستجو بر اساس عنوان کالا"), "دوربین");
    await user.click(screen.getByRole("combobox", { name: "فیلتر دسته‌بندی" }));
    await user.click(screen.getByRole("option", { name: camerasCategory.name }));

    await waitFor(() => {
      expect(router.state.location.search).toContain("search=");
      expect(router.state.location.search).toContain(`category=${camerasCategory.slug}`);
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
      expect(screen.queryByText("ساعت رومیزی برنجی قاجاری")).not.toBeInTheDocument();
    });
  });

  it("supports category chips and renders CAT-P07 empty state with filter reset", async () => {
    const user = userEvent.setup();
    vi.stubGlobal("fetch", createGuestCatalogFetch());

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
    });

    const chipsGroup = screen.getByRole("group", { name: "انتخاب سریع دسته‌بندی" });
    await user.click(within(chipsGroup).getByRole("button", { name: "لوازم خانگی" }));

    await waitFor(() => {
      expect(router.state.location.search).toBe("?category=home-appliances");
      expect(
        screen.getByText("کالایی با عنوان یا دسته‌بندی انتخاب‌شده یافت نشد"),
      ).toBeInTheDocument();
    });

    await user.click(screen.getByRole("button", { name: "پاک کردن فیلترها و نمایش همه کالاها" }));

    await waitFor(() => {
      expect(router.state.location.search).toBe("");
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
      expect(screen.getByText("ساعت رومیزی برنجی قاجاری")).toBeInTheDocument();
    });
  });

  it("renders error banner with retry button on OP-CAT-02 failure", async () => {
    const user = userEvent.setup();
    const baseFetch = createGuestCatalogFetch();
    let shouldFail = true;

    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>(async (input, init) => {
        const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
        if (url.startsWith(`${CATALOG_ENDPOINTS.OP_CAT_02.path}?`) && shouldFail) {
          return new Response(
            JSON.stringify({
              data: null,
              error: { code: "DATABASE_FAILURE", message: "Server error" },
              field_errors: {},
            }),
            { status: 500, headers: { "Content-Type": "application/json" } },
          );
        }
        return baseFetch(input, init);
      }),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("alert")).toHaveTextContent("دریافت فهرست کالاها با خطا مواجه شد.");
    });

    shouldFail = false;
    await user.click(screen.getByRole("button", { name: /تلاش مجدد/i }));

    await waitFor(() => {
      expect(screen.getByText("دوربین آنالوگ کانن AE-1 تمیز")).toBeInTheDocument();
    });
  });

  it("renders pagination controls when total_pages > 1 and syncs page param in URL", async () => {
    const user = userEvent.setup();
    const baseFetch = createGuestCatalogFetch();

    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>(async (input, init) => {
        const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
        if (url.startsWith(`${CATALOG_ENDPOINTS.OP_CAT_02.path}?`)) {
          const parsedUrl = new URL(url, "http://127.0.0.1:5173");
          const page = Number(parsedUrl.searchParams.get("page") ?? "1");
          return new Response(
            JSON.stringify({
              data: [
                {
                  id: page === 1 ? 201 : 202,
                  title: page === 1 ? "کالای صفحه اول" : "کالای صفحه دوم",
                  price: 1500000,
                  image_url: null,
                  category: MOCK_CATEGORIES[0] ?? null,
                  sale_type: "DIRECT",
                  is_available: true,
                  created_at: "2026-12-20T10:00:00+03:30",
                  auction_summary: null,
                },
              ],
              meta: { page, page_size: 12, total_items: 13, total_pages: 2 },
              error: null,
            }),
            { status: 200, headers: { "Content-Type": "application/json" } },
          );
        }
        return baseFetch(input, init);
      }),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByText("کالای صفحه اول")).toBeInTheDocument();
    });

    await user.click(screen.getByRole("button", { name: "صفحه بعد" }));

    await waitFor(() => {
      expect(router.state.location.search).toBe("?page=2");
      expect(screen.getByText("کالای صفحه دوم")).toBeInTheDocument();
    });
  });
});
