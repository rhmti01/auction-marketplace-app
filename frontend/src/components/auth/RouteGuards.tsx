import type { ReactNode } from "react";
import { Navigate, Outlet, useLocation } from "react-router";

import { useAuth } from "@/app/auth-context";

type GuardProps = {
  children?: ReactNode;
};

function SessionLoadingFallback() {
  return (
    <section className="py-8 text-center" aria-live="polite">
      <p className="text-muted-foreground text-sm">در حال بررسی وضعیت نشست...</p>
    </section>
  );
}

/**
 * محافظ مسیرهای خصوصی: مهمان را بدون بازپخش عملیات مسدودشده به /login هدایت می‌کند.
 */
export function ProtectedRoute({ children }: GuardProps) {
  const { status } = useAuth();
  const location = useLocation();

  if (status === "loading") {
    return <SessionLoadingFallback />;
  }

  if (status !== "authenticated") {
    return <Navigate to="/login" replace state={{ from: location.pathname }} />;
  }

  return children ? <>{children}</> : <Outlet />;
}

/**
 * محافظ مسیرهای مهمان (/login، /register): کاربر واردشده را به صفحه اصلی هدایت می‌کند.
 */
export function GuestOnlyRoute({ children }: GuardProps) {
  const { status } = useAuth();

  if (status === "loading") {
    return <SessionLoadingFallback />;
  }

  if (status === "authenticated") {
    return <Navigate to="/" replace />;
  }

  return children ? <>{children}</> : <Outlet />;
}
