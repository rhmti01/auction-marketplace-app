import { useState } from "react";
import { Menu, X } from "lucide-react";
import { Link, NavLink, Outlet, useLocation } from "react-router";

import { useAuth } from "@/app/auth-context";
import { BrandLogo } from "@/components/brand";
import { Button } from "@/components/ui/button";
import { logoutSession } from "@/lib/auth";
import { cn } from "@/lib/utils";

interface NavItem {
  to: string;
  label: string;
  end: boolean;
}

const GUEST_NAV_ITEMS: readonly NavItem[] = [
  { to: "/", label: "خانه", end: true },
  { to: "/products", label: "کاتالوگ کالاها", end: true },
  { to: "/login", label: "ورود", end: false },
  { to: "/register", label: "ثبت‌نام", end: false },
];

const AUTH_NAV_ITEMS: readonly NavItem[] = [
  { to: "/", label: "صفحه اصلی", end: true },
  { to: "/products", label: "کاتالوگ کالاها", end: true },
  { to: "/seller/products", label: "کالاهای من", end: false },
  { to: "/bids", label: "مزایده‌های من", end: false },
  { to: "/orders", label: "سفارش‌های من", end: false },
];

/**
 * پوسته واکنش‌گرای برنامه مطابق دیزاین سیستم «مزایده نگار» (Figma 66:1074 / S2-PB05-DS-02):
 * نوار اعتماد سرمه‌ای بالا، لوگوی بدون متن، کپسول ناوبری مرکزی بدون آیکون،
 * تفکیک منوی مهمان و کاربر واردشده، قرارگیری دکمه پروفایل کنار خروج، حذف کامل فوتر و حفظ خروج POST (PB03).
 */
export function AppShell() {
  const { isAuthenticated, clearSession } = useAuth();
  const location = useLocation();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [loggingOut, setLoggingOut] = useState(false);

  const navItems = isAuthenticated ? AUTH_NAV_ITEMS : GUEST_NAV_ITEMS;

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
      <header className="bg-card sticky top-0 z-50 border-b border-border">
        {/* نوار اعتماد سرمه‌ای بالا */}
        <div className="bg-navy text-white">
          <div className="mx-auto flex h-9 max-w-6xl items-center justify-between px-4 text-xs sm:px-6">
            <span className="font-bold text-[#FFC226]">
              مزایده نگار — سامانه شفاف فروش مستقیم و مزایده آنلاین کالا
            </span>
            <span className="hidden text-white/80 sm:inline">
              حساب واحد خریدار و فروشنده • زمان مرجع سرور • بدون پرداخت آنلاین
            </span>
          </div>
        </div>

        {/* هدر اصلی سفید */}
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between gap-4 px-4 sm:px-6">
          <Link
            to="/"
            className="inline-flex items-center gap-2.5 text-base font-bold tracking-tight text-navy"
          >
            <BrandLogo size={36} className="shrink-0" />
            <span>مزایده نگار</span>
          </Link>

          {/* کپسول ناوبری مرکزی بدون آیکون */}
          <nav
            aria-label="ناوبری اصلی"
            className="hidden items-center gap-1 rounded-lg border border-border bg-secondary/50 p-1 md:flex"
          >
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) =>
                  cn(
                    "rounded-lg px-4 py-1.5 text-sm font-medium transition-colors",
                    isActive
                      ? "bg-[#E8EFFA] text-[#0D47A1]"
                      : "text-muted-foreground hover:text-foreground",
                  )
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>

          {/* ناحیه اکشن‌ها (دسکتاپ) */}
          <div className="hidden items-center gap-2 md:flex">
            {isAuthenticated ? (
              <>
                <Button
                  asChild
                  variant="outline"
                  size="sm"
                  className="border-[#BFDBFE] bg-[#E8EFFA] text-[#0D47A1] hover:bg-[#DBEAFE]"
                >
                  <Link to="/profile">پروفایل</Link>
                </Button>
                <Button
                  type="button"
                  variant="outline"
                  size="sm"
                  disabled={loggingOut}
                  onClick={handleLogout}
                >
                  {loggingOut ? "در حال خروج..." : "خروج"}
                </Button>
              </>
            ) : null}
          </div>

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

        {/* منوی موبایل هم‌سطح بدون آیکون */}
        {mobileMenuOpen ? (
          <nav
            id="mobile-navigation"
            aria-label="ناوبری موبایل"
            className="border-t border-border bg-card px-4 py-3 md:hidden"
          >
            <div className="flex flex-col gap-1">
              {navItems.map((item) => (
                <NavLink
                  key={item.to}
                  to={item.to}
                  end={item.end}
                  onClick={() => setMobileMenuOpen(false)}
                  className={({ isActive }) =>
                    cn(
                      "rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                      isActive
                        ? "bg-[#E8EFFA] text-[#0D47A1]"
                        : "text-muted-foreground hover:text-foreground",
                    )
                  }
                >
                  {item.label}
                </NavLink>
              ))}

              {isAuthenticated ? (
                <div className="mt-2 flex flex-col gap-2">
                  <Button
                    asChild
                    variant="outline"
                    size="sm"
                    className="justify-center border-[#BFDBFE] bg-[#E8EFFA] text-[#0D47A1] hover:bg-[#DBEAFE]"
                  >
                    <Link to="/profile" onClick={() => setMobileMenuOpen(false)}>
                      پروفایل
                    </Link>
                  </Button>
                  <Button
                    type="button"
                    variant="outline"
                    size="sm"
                    className="justify-center"
                    disabled={loggingOut}
                    onClick={handleLogout}
                  >
                    {loggingOut ? "در حال خروج..." : "خروج"}
                  </Button>
                </div>
              ) : null}
            </div>
          </nav>
        ) : null}
      </header>

      <main className="mx-auto flex w-full max-w-6xl flex-1 flex-col px-4 py-8 sm:px-6">
        <div key={location.pathname} className="animate-page-enter flex flex-1 flex-col">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
