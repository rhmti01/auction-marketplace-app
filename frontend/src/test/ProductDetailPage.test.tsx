import { render, screen, waitFor, within } from "@testing-library/react";
import { createMemoryRouter } from "react-router";
import { afterEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import {
  ACCOUNTS_ENDPOINTS,
  createCatalogMockFetch,
  createInitialCatalogMockState,
  MOCK_SAFE_USER,
} from "@/mocks";

function createDetailFetch(userId: number | null) {
  const catalogFetch = createCatalogMockFetch(createInitialCatalogMockState(userId));
  return vi.fn<typeof globalThis.fetch>(async (input, init) => {
    const url = typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
    if (url === ACCOUNTS_ENDPOINTS.OP_ACC_01.path) {
      return new Response(
        JSON.stringify({
          data: userId
            ? { authenticated: true, user: { ...MOCK_SAFE_USER, id: userId } }
            : { authenticated: false, user: null },
          meta: null,
          error: null,
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    }
    return catalogFetch(input, init);
  });
}

describe("S2-PB09-FE-01 ProductDetailPage (CAT-P02)", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("renders guest view with Emerald DIRECT styling, safe seller DTO (DEC-26), and /login CTA", async () => {
    vi.stubGlobal("fetch", createDetailFetch(null));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/101"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "دوربین آنالوگ کانن AE-1 تمیز" }),
      ).toBeInTheDocument();
    });

    expect(container.querySelector('[data-state="guest"]')).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "ورود به حساب کاربری" })).toHaveAttribute(
      "href",
      "/login",
    );
    expect(screen.getByText(/قیمت ثابت کالا/)).toBeInTheDocument();
    expect(screen.getByText(/سارا احمدی/)).toBeInTheDocument();
    const main = within(screen.getByRole("main"));
    expect(main.queryByText(/فروخته‌شده/)).not.toBeInTheDocument();
    expect(main.queryByText(/پرداخت آنلاین/)).not.toBeInTheDocument();
    expect(main.queryByText(/@/)).not.toBeInTheDocument();
  });

  it("renders owner view with edit link and hides purchase/bid buttons", async () => {
    vi.stubGlobal("fetch", createDetailFetch(12));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/101"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(container.querySelector('[data-state="owner"]')).toBeInTheDocument();
    });

    expect(screen.getByRole("link", { name: "ویرایش کالا" })).toHaveAttribute(
      "href",
      "/products/101/edit",
    );
    expect(screen.queryByRole("button", { name: /خرید مستقیم/i })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: /پیشنهاد مزایده/i })).not.toBeInTheDocument();
  });

  it("renders authenticated buyer Sprint 3 slot for DIRECT (Emerald) and AUCTION (Gold)", async () => {
    vi.stubGlobal("fetch", createDetailFetch(24));

    const directRouter = createMemoryRouter(appRoutes, { initialEntries: ["/products/101"] });
    const { container, unmount } = render(<App router={directRouter} />);

    await waitFor(() => {
      expect(container.querySelector('[data-state="buyer"]')).toBeInTheDocument();
    });
    expect(container.querySelector('[data-slot="sprint3-action-slot"]')).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: /ادامه و تأیید خرید مستقیم/i }),
    ).toBeDisabled();
    unmount();

    vi.stubGlobal("fetch", createDetailFetch(12));
    const auctionRouter = createMemoryRouter(appRoutes, { initialEntries: ["/products/102"] });
    const { container: auctionContainer } = render(<App router={auctionRouter} />);

    await waitFor(() => {
      expect(auctionContainer.querySelector('[data-state="buyer"]')).toBeInTheDocument();
    });
    expect(screen.getByText(/قیمت پایه مزایده/)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /ثبت پیشنهاد مزایده/i })).toBeDisabled();
  });

  it("renders unavailable product cleanly without fake sold label (BR-14)", async () => {
    vi.stubGlobal("fetch", createDetailFetch(24));

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/products/103"] });
    const { container } = render(<App router={router} />);

    await waitFor(() => {
      expect(container.querySelector('[data-state="unavailable"]')).toBeInTheDocument();
    });

    expect(screen.getByText("کالای بسته / غیرفعال")).toBeInTheDocument();
    expect(screen.queryByText(/فروخته‌شده/)).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: /خرید مستقیم/i })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: /پیشنهاد مزایده/i })).not.toBeInTheDocument();
  });

  it("renders 404 state for missing or invalid product id", async () => {
    vi.stubGlobal("fetch", createDetailFetch(null));

    const missingRouter = createMemoryRouter(appRoutes, { initialEntries: ["/products/9999"] });
    const { unmount } = render(<App router={missingRouter} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "کالای درخواستی یافت نشد" }),
      ).toBeInTheDocument();
    });
    expect(screen.getByRole("link", { name: "بازگشت به کاتالوگ کالاها" })).toHaveAttribute(
      "href",
      "/products",
    );
    unmount();

    const invalidRouter = createMemoryRouter(appRoutes, { initialEntries: ["/products/invalid"] });
    render(<App router={invalidRouter} />);

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "کالای درخواستی یافت نشد" }),
      ).toBeInTheDocument();
    });
  });
});
