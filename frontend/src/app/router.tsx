import { createBrowserRouter, type RouteObject } from "react-router";

import { AppShell } from "@/components/layout/AppShell";
import { FoundationShellPage } from "@/pages/FoundationShellPage";
import { NotFoundShellPage } from "@/pages/NotFoundShellPage";

/**
 * پیکربندی مسیرهای اسپرینت ۱ منطبق با مسیرهای محصول در DEC-28.
 * صفحات ویژگی (/login، /register، /profile) تا زمان تکمیل تسک‌های اختصاصی
 * به‌صورت موقت نمایش داده می‌شوند.
 */
export const appRoutes: RouteObject[] = [
  {
    path: "/",
    element: <AppShell />,
    children: [
      {
        index: true,
        element: <FoundationShellPage />,
      },
      {
        path: "login",
        element: (
          <section className="space-y-2" aria-label="ورود به حساب کاربری">
            <h1 className="text-2xl font-semibold tracking-tight">ورود به حساب کاربری</h1>
            <p className="text-muted-foreground text-sm">
              صفحه ورود (ACC-P02) در تسک S1-PB02-FE-02 پیاده‌سازی می‌شود.
            </p>
          </section>
        ),
      },
      {
        path: "register",
        element: (
          <section className="space-y-2" aria-label="ایجاد حساب کاربری">
            <h1 className="text-2xl font-semibold tracking-tight">ایجاد حساب کاربری</h1>
            <p className="text-muted-foreground text-sm">
              صفحه ثبت‌نام (ACC-P01) در تسک S1-PB01-FE-01 پیاده‌سازی می‌شود.
            </p>
          </section>
        ),
      },
      {
        path: "profile",
        element: (
          <section className="space-y-2" aria-label="پروفایل کاربری">
            <h1 className="text-2xl font-semibold tracking-tight">پروفایل کاربری</h1>
            <p className="text-muted-foreground text-sm">
              صفحه پروفایل (ACC-P03 / ACC-P04) در تسک S1-PB04-FE-01 پیاده‌سازی می‌شود.
            </p>
          </section>
        ),
      },
      {
        path: "*",
        element: <NotFoundShellPage />,
      },
    ],
  },
];

export function createAppRouter() {
  return createBrowserRouter(appRoutes);
}
