import { ShieldCheck } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

const FOUNDATION_MODULES = [
  "React + Vite + TypeScript سخت‌گیرانه",
  "مسیریابی با React Router v8",
  "پیکربندی پایه Tailwind CSS + shadcn/ui",
  "آماده‌سازی یکپارچه React Hook Form",
  "آداپتور ارتباطی Native Fetch",
  "پیکربندی تست Vitest + RTL + Playwright",
] as const;

/**
 * نمای اولیه صفحه اصلی تا پیش از اتصال کامل صفحه کاتالوگ کالا (CAT-P01).
 */
export function FoundationShellPage() {
  return (
    <section className="space-y-6" aria-labelledby="foundation-heading">
      <div className="space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="outline">منطبق با ADR-001</Badge>
          <Badge variant="outline">پراکسی /api/v1 فعال (DEC-33)</Badge>
        </div>
        <h1 id="foundation-heading" className="text-2xl font-semibold tracking-tight">
          زیرساخت فرانت‌اند آماده است
        </h1>
        <p className="text-muted-foreground max-w-2xl text-sm">
          این پوسته پایه، رندر React، مسیریابی، استایل‌دهی راست‌به‌چپ، بررسی نوع و ابزارهای تست
          اسپرینت ۱ را در ساختار Monorepo تایید می‌کند.
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-base">
            <ShieldCheck className="size-4" aria-hidden="true" />
            <span>قابلیت‌های پایه راه‌اندازی‌شده</span>
          </CardTitle>
          <CardDescription>
            مسیرهای اسپرینت ۱ (ورود، ثبت‌نام، پروفایل) در ناوبری ثبت شده‌اند و در تسک‌های بعدی
            تکمیل می‌شوند.
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <ul className="grid gap-2 text-sm sm:grid-cols-2">
            {FOUNDATION_MODULES.map((item) => (
              <li key={item} className="bg-muted/50 rounded-md border px-3 py-2">
                {item}
              </li>
            ))}
          </ul>
          <div className="flex flex-wrap items-center gap-3 pt-1">
            <Button type="button" variant="secondary" disabled>
              کاتالوگ کالا در اسپرینت ۲ متصل می‌شود
            </Button>
          </div>
        </CardContent>
      </Card>
    </section>
  );
}
