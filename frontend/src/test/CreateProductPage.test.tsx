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
  MOCK_CATEGORIES,
  MOCK_CSRF_TOKEN,
  MOCK_SAFE_USER,
} from "@/mocks";

const FIRST_CATEGORY = MOCK_CATEGORIES[0]!;

function createAuthenticatedFetch(catalogFetch = createCatalogMockFetch(createInitialCatalogMockState(MOCK_SAFE_USER.id))) {
  return vi.fn<typeof globalThis.fetch>(async (input, init) => {
    const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
    if (url === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
      return new Response(
        JSON.stringify({
          data: { authenticated: true, user: MOCK_SAFE_USER },
          meta: null,
          error: null,
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    }
    return catalogFetch(input, init);
  });
}

describe("S2-PB06-FE-01 CreateProductPage (CAT-P03)", () => {
  beforeEach(() => {
    document.cookie = `csrftoken=${MOCK_CSRF_TOKEN}; path=/`;
    vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:http://localhost/mock-preview");
    vi.spyOn(URL, "revokeObjectURL").mockImplementation(() => {});
  });

  afterEach(() => {
    vi.restoreAllMocks();
    document.cookie = "csrftoken=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  });

  it("redirects unauthenticated guest users from /products/new to /login", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof globalThis.fetch>().mockResolvedValue(
        new Response(
          JSON.stringify({ data: { authenticated: false, user: null }, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        ),
      ),
    );

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" }),
      ).toBeInTheDocument();
    });
  });

  it("loads OP-CAT-01 categories, renders RTL desktop/mobile layout, and never exposes seller or is_available", async () => {
    vi.stubGlobal("fetch", createAuthenticatedFetch());

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("heading", { level: 1, name: "ثبت کالای جدید" })).toBeInTheDocument();
    });

    expect(container.querySelector('[dir="rtl"][lang="fa"]')).toBeInTheDocument();
    expect(container.querySelector(".lg\\:grid-cols-12")).toBeInTheDocument();
    expect(container.querySelector(".lg\\:col-span-8")).toBeInTheDocument();
    expect(container.querySelector(".lg\\:col-span-4")).toBeInTheDocument();

    await waitFor(() => {
      expect(screen.getByRole("combobox", { name: /دسته‌بندی/i })).not.toBeDisabled();
    });

    expect(screen.queryByLabelText(/seller/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/فروشنده/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/is_available/i)).not.toBeInTheDocument();
    expect(container.querySelector('input[name="seller"]')).not.toBeInTheDocument();
    expect(container.querySelector('input[name="is_available"]')).not.toBeInTheDocument();
  });

  it("submits DIRECT product without optional category/image via FormData + X-CSRFToken and redirects", async () => {
    const user = userEvent.setup();
    const fetchMock = createAuthenticatedFetch();
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("combobox", { name: /دسته‌بندی/i })).not.toBeDisabled();
    });

    await user.type(screen.getByLabelText(/عنوان کالا/i), "دوربین آنالوگ کلکسیونی");
    await user.type(screen.getByLabelText(/توضیحات کالا/i), "کاملاً سالم به همراه لنز ۵۰ میلی‌متری");
    await user.type(screen.getByLabelText(/قیمت فروش مستقیم/i), "8500000");

    await user.click(screen.getByRole("button", { name: "ثبت و انتشار کالا" }));

    await waitFor(() => {
      expect(router.state.location.pathname).toBe("/products/105");
    });

    const postCall = fetchMock.mock.calls.find(
      ([input, init]) => input === CATALOG_ENDPOINTS.OP_CAT_03.path && init?.method === "POST",
    );
    expect(postCall).toBeDefined();
    const init = postCall![1]!;
    expect(init.credentials).toBe("include");
    expect(new Headers(init.headers).get("X-CSRFToken")).toBe(MOCK_CSRF_TOKEN);
    expect(init.body).toBeInstanceOf(FormData);

    const body = init.body as FormData;
    expect(body.get("title")).toBe("دوربین آنالوگ کلکسیونی");
    expect(body.get("description")).toBe("کاملاً سالم به همراه لنز ۵۰ میلی‌متری");
    expect(body.get("price")).toBe("8500000");
    expect(body.get("sale_type")).toBe("DIRECT");
    expect(body.has("category")).toBe(false);
    expect(body.has("image")).toBe(false);
    expect(body.has("seller")).toBe(false);
    expect(body.has("is_available")).toBe(false);
  });

  it("previews, removes, and uploads optional image + category in FormData", async () => {
    const user = userEvent.setup();
    const fetchMock = createAuthenticatedFetch();
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("combobox", { name: /دسته‌بندی/i })).not.toBeDisabled();
    });

    const fileInput = screen.getByLabelText(/برای انتخاب تصویر کلیک کنید/i) as HTMLInputElement;
    const firstFile = new File(["img-bytes"], "watch.png", { type: "image/png" });
    await user.upload(fileInput, firstFile);

    expect(screen.getByAltText("پیش‌نمایش watch.png")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /حذف تصویر/i }));
    expect(screen.queryByAltText("پیش‌نمایش watch.png")).not.toBeInTheDocument();

    const secondFile = new File(["img-bytes-2"], "camera.webp", { type: "image/webp" });
    await user.upload(fileInput, secondFile);
    expect(screen.getByAltText("پیش‌نمایش camera.webp")).toBeInTheDocument();

    await user.click(screen.getByRole("combobox", { name: /دسته‌بندی/i }));
    await user.click(screen.getByRole("option", { name: FIRST_CATEGORY.name }));
    await user.type(screen.getByLabelText(/عنوان کالا/i), "ساعت سیکو ۵");
    await user.type(screen.getByLabelText(/توضیحات کالا/i), "اصل ژاپن در حد نو");
    await user.type(screen.getByLabelText(/قیمت فروش مستقیم/i), "12500000");

    await user.click(screen.getByRole("button", { name: "ثبت و انتشار کالا" }));

    await waitFor(() => {
      expect(router.state.location.pathname).toBe("/products/105");
    });

    const postCall = fetchMock.mock.calls.find(
      ([input, init]) => input === CATALOG_ENDPOINTS.OP_CAT_03.path && init?.method === "POST",
    );
    const body = postCall![1]!.body as FormData;
    expect(body.get("category")).toBe(String(FIRST_CATEGORY.id));
    expect(body.get("image")).toBeInstanceOf(File);
    expect((body.get("image") as File).name).toBe("camera.webp");
  });

  it("renders Sprint 3 PB11 slot when switching to AUCTION and maps FIELD_INVALID errors", async () => {
    const user = userEvent.setup();
    const fetchMock = createAuthenticatedFetch();
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("heading", { level: 1, name: "ثبت کالای جدید" })).toBeInTheDocument();
    });

    expect(container.querySelector('[data-slot="auction-schedule-pb11"]')).not.toBeInTheDocument();

    await user.click(screen.getByText("مزایده آنلاین"));

    const slot = container.querySelector('[data-slot="auction-schedule-pb11"]');
    expect(slot).toBeInTheDocument();
    expect(screen.getByLabelText("زمان شروع مزایده")).toBeDisabled();
    expect(screen.getByLabelText("زمان پایان مزایده")).toBeDisabled();

    await user.type(screen.getByLabelText(/عنوان کالا/i), "تابلو نقاشی");
    await user.type(screen.getByLabelText(/توضیحات کالا/i), "اثر هنری");
    await user.type(screen.getByLabelText(/قیمت پایه مزایده/i), "5000000");
    await user.click(screen.getByRole("button", { name: "ثبت و انتشار کالا" }));

    await waitFor(() => {
      expect(
        screen.getByText("ثبت کالای مزایده‌ای تا فعال‌سازی ایجاد اتمیک مزایده در اسپرینت ۳ غیرفعال است."),
      ).toBeInTheDocument();
    });
  });

  it("maps 400 FIELD_INVALID server errors onto RHF fields and disables submit while pending", async () => {
    const user = userEvent.setup();
    let resolvePost!: (value: Response) => void;
    const pendingPost = new Promise<Response>((resolve) => {
      resolvePost = resolve;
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
      if (input === CATALOG_ENDPOINTS.OP_CAT_01.path) {
        return new Response(
          JSON.stringify({ data: MOCK_CATEGORIES, meta: null, error: null }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      if (input === CATALOG_ENDPOINTS.OP_CAT_03.path && init?.method === "POST") {
        return pendingPost;
      }
      return new Response(null, { status: 404 });
    });
    vi.stubGlobal("fetch", fetchMock);

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/new"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("combobox", { name: /دسته‌بندی/i })).not.toBeDisabled();
    });

    await user.type(screen.getByLabelText(/عنوان کالا/i), "کالای تستی");
    await user.type(screen.getByLabelText(/توضیحات کالا/i), "توضیحات تستی");
    await user.type(screen.getByLabelText(/قیمت فروش مستقیم/i), "100000");

    const submitButton = screen.getByRole("button", { name: "ثبت و انتشار کالا" });
    await user.click(submitButton);

    await waitFor(() => {
      expect(screen.getByRole("button", { name: "در حال ثبت کالا..." })).toBeDisabled();
    });

    resolvePost(
      new Response(
        JSON.stringify({
          data: null,
          error: { code: "FIELD_INVALID", message: "لطفاً خطاهای مشخص‌شده در فرم را برطرف کنید." },
          field_errors: {
            title: [{ message: "عنوان از سرور رد شد.", code: "invalid" }],
            price: [{ message: "قیمت نامعتبر از سرور.", code: "invalid" }],
          },
        }),
        { status: 400, headers: { "Content-Type": "application/json" } },
      ),
    );

    await waitFor(() => {
      expect(screen.getByText("عنوان از سرور رد شد.")).toBeInTheDocument();
      expect(screen.getByText("قیمت نامعتبر از سرور.")).toBeInTheDocument();
      expect(screen.getByText("لطفاً خطاهای مشخص‌شده در فرم را برطرف کنید.")).toBeInTheDocument();
      expect(screen.getByRole("button", { name: "ثبت و انتشار کالا" })).not.toBeDisabled();
    });
  });
});
