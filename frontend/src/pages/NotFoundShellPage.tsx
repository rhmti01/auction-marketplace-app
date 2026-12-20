import { Link } from "react-router";

import { BrandLogo } from "@/components/brand";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

/** صفحه پیش‌فرض برای مسیرهای نامعتبر یا پیکربندی‌نشده (DEC-28). */
export function NotFoundShellPage() {
  return (
    <section
      className="mx-auto flex w-full max-w-lg items-center justify-center py-12"
      aria-labelledby="not-found-heading"
    >
      <Card className="w-full overflow-hidden rounded-2xl border-[#E2E8F0] bg-white text-center shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
        <CardHeader className="space-y-3 pb-4 pt-8">
          <div className="mx-auto flex items-center justify-center gap-2.5">
            <BrandLogo size={36} />
            <span className="text-base font-extrabold text-[#0D2B59]">مزایده نگار</span>
          </div>
          <p className="text-5xl font-black tracking-tight text-[#0D47A1]" aria-hidden="true">
            ۴۰۴
          </p>
          <CardTitle>
            <h1 id="not-found-heading" className="text-xl font-bold text-[#0D2B59]">
              صفحه مورد نظر یافت نشد
            </h1>
          </CardTitle>
          <CardDescription className="mx-auto max-w-sm text-sm leading-relaxed text-[#64748B]">
            مسیر درخواستی در ساختار فعلی برنامه تعریف نشده یا هنوز پیاده‌سازی نشده است.
          </CardDescription>
        </CardHeader>
        <CardContent className="pb-8 pt-2">
          <Button
            asChild
            variant="outline"
            className="h-10 rounded-xl border-[#CBD5E1] px-6 text-sm font-semibold text-[#0D2B59] hover:border-[#0D47A1] hover:bg-[#E8EFFA] hover:text-[#0D47A1]"
          >
            <Link to="/">بازگشت به صفحه اصلی</Link>
          </Button>
        </CardContent>
      </Card>
    </section>
  );
}
