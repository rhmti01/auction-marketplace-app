import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { afterEach, describe, expect, it, vi } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";
import { MOCK_SAFE_USER } from "@/mocks";

describe("S1-PB01-INFRA-01 Application Shell & Router", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("renders the RTL Persian shell and desktop primary navigation on root path", async () => {
    const router = createMemoryRouter(appRoutes, { initialEntries: ["/"] });
    const { container } = render(<App router={router} />);

    expect(container.querySelector('[dir="rtl"][lang="fa"]')).toBeInTheDocument();
    expect(screen.getByRole("banner")).toBeInTheDocument();
    expect(screen.getByRole("main")).toBeInTheDocument();
    expect(screen.queryByRole("contentinfo")).not.toBeInTheDocument();
    expect(screen.getByRole("link", { name: /مزایده نگار/i })).toHaveAttribute("href", "/");
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن",
      }),
    ).toBeInTheDocument();

    const desktopNav = screen.getByRole("navigation", { name: "ناوبری اصلی" });
    expect(within(desktopNav).getByRole("link", { name: "خانه" })).toHaveAttribute("href", "/");
    expect(within(desktopNav).getByRole("link", { name: "ورود" })).toHaveAttribute(
      "href",
      "/login",
    );
    expect(within(desktopNav).getByRole("link", { name: "ثبت‌نام" })).toHaveAttribute(
      "href",
      "/register",
    );
    expect(within(desktopNav).queryByRole("link", { name: "پروفایل" })).not.toBeInTheDocument();
  });

  it("toggles mobile navigation menu and navigates to product routes", async () => {
    const user = userEvent.setup();
    const router = createMemoryRouter(appRoutes, { initialEntries: ["/"] });
    render(<App router={router} />);

    const toggleButton = screen.getByRole("button", { name: "باز کردن منوی ناوبری" });
    expect(toggleButton).toHaveAttribute("aria-expanded", "false");
    expect(screen.queryByRole("navigation", { name: "ناوبری موبایل" })).not.toBeInTheDocument();

    await user.click(toggleButton);
    expect(screen.getByRole("button", { name: "بستن منوی ناوبری" })).toHaveAttribute(
      "aria-expanded",
      "true",
    );

    const mobileNav = screen.getByRole("navigation", { name: "ناوبری موبایل" });
    await user.click(within(mobileNav).getByRole("link", { name: "ثبت‌نام" }));

    await waitFor(() => {
      expect(
        screen.getByRole("heading", { level: 1, name: "ایجاد حساب کاربری" }),
      ).toBeInTheDocument();
    });
    expect(screen.queryByRole("navigation", { name: "ناوبری موبایل" })).not.toBeInTheDocument();
  });

  it.each([
    ["/login", "ورود به حساب کاربری"],
    ["/register", "ایجاد حساب کاربری"],
  ])("resolves guest Sprint 1 route %s", async (path, headingText) => {
    const router = createMemoryRouter(appRoutes, { initialEntries: [path] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("heading", { level: 1, name: headingText })).toBeInTheDocument();
    });
  });

  it("resolves protected /profile route for authenticated users", async () => {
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

    const router = createMemoryRouter(appRoutes, { initialEntries: ["/profile"] });
    render(<App router={router} />);

    await waitFor(() => {
      expect(screen.getByRole("heading", { level: 1, name: "پروفایل کاربری" })).toBeInTheDocument();
    });
  });

  it("renders neutral fallback notice with accessible heading for unconfigured paths", () => {
    const router = createMemoryRouter(appRoutes, {
      initialEntries: ["/unconfigured-path"],
    });
    render(<App router={router} />);

    expect(
      screen.getByRole("heading", { level: 1, name: "صفحه مورد نظر یافت نشد" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "بازگشت به صفحه اصلی" }),
    ).toHaveAttribute("href", "/");
  });
});
