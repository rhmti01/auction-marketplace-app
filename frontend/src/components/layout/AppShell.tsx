import { useState } from "react";
import { Layers, LogOut, Menu, X } from "lucide-react";
import { Link, NavLink, Outlet } from "react-router";

import { useAuth } from "@/app/auth-context";
import { Button } from "@/components/ui/button";
import { logoutSession } from "@/lib/auth";
import { cn } from "@/lib/utils";

const NAV_ITEMS = [
  { to: "/", label: "خانه", end: true },
  { to: "/login", label: "ورود", end: false },
  { to: "/register", label: "ثبت‌نام", end: false },
  { to: "/profile", label: "پروفایل", end: false },
] as const;

/**
 * پوسته واکنش‌گرای برنامه برای ناوبری اسپرینت ۱ (DEC-28) و عملیات خروج (ACC-P05).
 * شامل ناوبری خطی دسکتاپ و منوی بازشونده موبایل با چیدمان راست‌به‌چپ.
 */
export function AppShell() {
  const { isAuthenticated, clearSession } = useAuth();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [loggingOut, setLoggingOut] = useState(false);

  const handleLogout = async () => {
    if (loggingOut) {
      return;
    }
    setLoggingOut(true);
    try {
      await logoutSession();
      clearSession();
      setMobileMenuOpen(false);
    } catch {
      // در صورت خطای 401، http.ts نشست کلاینت را پاک می‌کند
    } finally {
      setLoggingOut(false);
    }
  };

  return (
    <div dir="rtl" lang="fa" className="bg-background text-foreground flex min-h-screen flex-col">
      <header className="border-b">
        <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4 sm:px-6">
          <Link
            to="/"
            className="inline-flex items-center gap-2 text-sm font-semibold tracking-tight"
          >
            <Layers className="size-4" aria-hidden="true" />
            <span>بازارچه مزایده</span>
          </Link>

          <nav aria-label="ناوبری اصلی" className="hidden items-center gap-1 md:flex">
            {NAV_ITEMS.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) =>
                  cn(
                    "rounded-md px-3 py-1.5 text-sm font-medium transition-colors",
                    isActive
                      ? "bg-secondary text-secondary-foreground"
                      : "text-muted-foreground hover:bg-muted hover:text-foreground",
                  )
                }
              >
                {item.label}
              </NavLink>
            ))}

            {isAuthenticated ? (
              <Button
                type="button"
                variant="outline"
                size="sm"
                className="mr-2 gap-1.5"
                disabled={loggingOut}
                onClick={handleLogout}
              >
                <LogOut className="size-4" aria-hidden="true" />
                <span>{loggingOut ? "در حال خروج..." : "خروج"}</span>
              </Button>
            ) : null}
          </nav>

          <Button
            type="button"
            variant="ghost"
            size="icon"
            className="md:hidden"
            aria-label={mobileMenuOpen ? "بستن منوی ناوبری" : "باز کردن منوی ناوبری"}
            aria-expanded={mobileMenuOpen}
            aria-controls="mobile-navigation"
            onClick={() => setMobileMenuOpen((open) => !open)}
          >
            {mobileMenuOpen ? (
              <X className="size-5" aria-hidden="true" />
            ) : (
              <Menu className="size-5" aria-hidden="true" />
            )}
          </Button>
        </div>

        {mobileMenuOpen ? (
          <nav
            id="mobile-navigation"
            aria-label="ناوبری موبایل"
            className="border-t px-4 py-3 md:hidden"
          >
            <div className="flex flex-col gap-1">
              {NAV_ITEMS.map((item) => (
                <NavLink
                  key={item.to}
                  to={item.to}
                  end={item.end}
                  onClick={() => setMobileMenuOpen(false)}
                  className={({ isActive }) =>
                    cn(
                      "rounded-md px-3 py-2 text-sm font-medium transition-colors",
                      isActive
                        ? "bg-secondary text-secondary-foreground"
                        : "text-muted-foreground hover:bg-muted hover:text-foreground",
                    )
                  }
                >
                  {item.label}
                </NavLink>
              ))}

              {isAuthenticated ? (
                <Button
                  type="button"
                  variant="outline"
                  size="sm"
                  className="mt-2 justify-start gap-1.5"
                  disabled={loggingOut}
                  onClick={handleLogout}
                >
                  <LogOut className="size-4" aria-hidden="true" />
                  <span>{loggingOut ? "در حال خروج..." : "خروج"}</span>
                </Button>
              ) : null}
            </div>
          </nav>
        ) : null}
      </header>

      <main className="mx-auto flex w-full max-w-5xl flex-1 flex-col px-4 py-8 sm:px-6">
        <Outlet />
      </main>

      <footer className="border-t">
        <div className="text-muted-foreground mx-auto flex max-w-5xl items-center justify-between px-4 py-4 text-xs sm:px-6">
          <span>سامانه مزایده و حراج آنلاین</span>
          <span>اسپرینت ۱ — زیرساخت ناوبری و پراکسی</span>
        </div>
      </footer>
    </div>
  );
}
