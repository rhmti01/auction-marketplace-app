import { Link } from "react-router";

import { useAuth } from "@/app/auth-context";
import { BrandLogo } from "@/components/brand";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";

const STEPS = [
  {
    title: "گام ۱ • ایجاد حساب واحد",
    description:
      "تنها با ایمیل و شماره موبایل ۱۱ رقمی ثبت‌نام کنید. بدون نام کاربری عمومی، همزمان دسترسی خریدار و فروشنده در اختیار شماست.",
  },
  {
    title: "گام ۲ • انتخاب مسیر معامله",
    description:
      "کالای خود را با قیمت ثابت (فروش مستقیم) یا با قیمت پایه و بازه زمانی مشخص (مزایده آنلاین) عرضه کنید یا به‌عنوان خریدار مشارکت نمایید.",
  },
  {
    title: "گام ۳ • ثبت مطمئن نتیجه",
    description:
      "سفارش خرید مستقیم یا برنده نهایی مزایده با کنترل همزمانی سرور ثبت می‌شود و هیچ پرداخت آنلاینی داخل سامانه انجام نمی‌گیرد.",
  },
] as const;

/**
 * صفحه اصلی (لندینگ پیج) سامانه مزایده نگار (S1-01 — ROOT-P01).
 * منطبق با طراحی فیگما (Desktop & Mobile)، بدون فوتر و با دسترسی سریع مهمان.
 */
export function FoundationShellPage() {
  const { isAuthenticated } = useAuth();

  return (
    <div className="space-y-16 py-6 sm:space-y-24 sm:py-12">
      {/* بخش Hero */}
      <section
        aria-labelledby="landing-hero-heading"
        className="grid items-center gap-8 lg:grid-cols-12 lg:gap-10"
      >
        <div className="order-2 space-y-6 text-center lg:order-1 lg:col-span-7 lg:text-right">
          <div className="inline-flex items-center rounded-full bg-[#E8EFFA] px-4 py-1.5 text-xs font-bold text-[#0D47A1]">
            پلتفرم شفاف معامله آنلاین • بدون پرداخت درون‌سامانه
          </div>

          <h1
            id="landing-hero-heading"
            className="text-2xl font-extrabold leading-tight tracking-tight text-[#0D2B59] sm:text-4xl sm:leading-[1.35]"
          >
            خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن
          </h1>

          <p className="mx-auto max-w-2xl text-sm leading-7 text-[#64748B] sm:text-base lg:mx-0">
            در «مزایده نگار» با یک حساب کاربری واحد هم فروشنده‌اید و هم خریدار. کالا را با قیمت
            ثابت بفروشید یا در مزایده‌ای با زمان مرجع سرور و رقابت شفاف شرکت کنید؛ نتیجه هر معامله
            بدون پیچیدگی اضافی ثبت می‌شود.
          </p>

          <div className="flex flex-col items-stretch justify-center gap-3 pt-1 sm:flex-row sm:items-center lg:justify-start">
            {isAuthenticated ? (
              <Button
                asChild
                className="h-11 rounded-xl bg-[#0D47A1] px-7 text-sm font-bold text-white shadow-sm transition-colors hover:bg-[#0A3882]"
              >
                <Link to="/profile">مشاهده حساب کاربری من</Link>
              </Button>
            ) : (
              <>
                <Button
                  asChild
                  className="h-11 rounded-xl bg-[#0D47A1] px-7 text-sm font-bold text-white shadow-sm transition-colors hover:bg-[#0A3882]"
                >
                  <Link to="/register">شروع و ایجاد حساب رایگان</Link>
                </Button>
                <Button
                  asChild
                  variant="outline"
                  className="h-11 rounded-xl border-[#CBD5E1] bg-white px-7 text-sm font-bold text-[#0D2B59] transition-colors hover:border-[#0D47A1] hover:bg-[#E8EFFA] hover:text-[#0D47A1]"
                >
                  <Link to="/login">ورود به حساب کاربری</Link>
                </Button>
              </>
            )}
          </div>
        </div>

        {/* کارت برند و معرفی کوتاه */}
        <div className="order-1 lg:order-2 lg:col-span-5">
          <Card className="mx-auto flex max-w-md flex-col items-center gap-5 rounded-2xl border border-[#E2E8F0] bg-white p-8 text-center shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
            <BrandLogo size={108} className="drop-shadow-sm" />
            <div className="space-y-1">
              <p className="text-xl font-extrabold text-[#0D2B59]">مزایده نگار</p>
            </div>
            <div className="flex flex-wrap items-center justify-center gap-2.5">
              <span className="inline-flex items-center rounded-full border border-[#A7F3D0] bg-[#ECFDF5] px-3.5 py-1.5 text-xs font-bold text-[#059669]">
                فروش مستقیم • قیمت ثابت
              </span>
              <span className="inline-flex items-center rounded-full border border-[#FDE68A] bg-[#FFFBEB] px-3.5 py-1.5 text-xs font-bold text-[#B45309]">
                مزایده آنلاین • قیمت پایه
              </span>
            </div>
            <p className="text-xs text-[#64748B]">
              یک حساب کاربری برای عرضه کالا، خرید فوری و شرکت در مزایده
            </p>
          </Card>
        </div>
      </section>

      {/* بخش ۳ گام */}
      <section aria-labelledby="how-it-works-heading" className="space-y-8">
        <h2
          id="how-it-works-heading"
          className="text-center text-lg font-extrabold text-[#0D2B59] sm:text-xl"
        >
          مزایده نگار در ۳ گام ساده چطور کار می‌کند؟
        </h2>

        <div className="grid gap-4 md:grid-cols-3">
          {STEPS.map((step) => (
            <Card
              key={step.title}
              className="rounded-2xl border border-[#E2E8F0] bg-white p-6 shadow-[0_4px_16px_rgba(13,43,89,0.04)]"
            >
              <h3 className="text-sm font-extrabold text-[#0D47A1]">{step.title}</h3>
              <p className="mt-2.5 text-xs leading-6 text-[#475569] sm:text-[13px]">
                {step.description}
              </p>
            </Card>
          ))}
        </div>
      </section>

      {/* بخش دو مسیر شفاف معامله */}
      <section aria-labelledby="two-paths-heading" className="space-y-8">
        <h2
          id="two-paths-heading"
          className="text-center text-lg font-extrabold text-[#0D2B59] sm:text-xl"
        >
          دو مسیر شفاف معامله در مزایده نگار
        </h2>

        <div className="grid gap-5 md:grid-cols-2">
          <div className="rounded-2xl border border-[#6EE7B7] bg-gradient-to-br from-[#D1FAE5] to-[#ECFDF5] p-6 sm:p-7">
            <h3 className="text-base font-extrabold text-[#065F46]">
              خرید مستقیم — قیمت ثابت و ثبت آنی سفارش
            </h3>
            <ul className="mt-3 space-y-2 text-xs leading-6 text-[#065F46]/90 sm:text-sm">
              <li>• مناسب خرید فوری با قیمت مشخص بدون انتظار تا پایان مهلت مزایده</li>
              <li>• ثبت قطعی سفارش برای نخستین خریدار و نمایش شفاف وضعیت کالا</li>
            </ul>
          </div>

          <div className="rounded-2xl border border-[#FCD34D] bg-gradient-to-br from-[#FEF3C7] to-[#FFFBEB] p-6 sm:p-7">
            <h3 className="text-base font-extrabold text-[#92400E]">
              مزایده آنلاین — قیمت پایه و رقابت زمانی
            </h3>
            <ul className="mt-3 space-y-2 text-xs leading-6 text-[#92400E]/90 sm:text-sm">
              <li>• شروع با قیمت پایه و زمان پایان دقیق مبتنی بر ساعت سرور</li>
              <li>• ثبت پیشنهاد بالاتر از بیشترین قیمت فعلی با کنترل همزمانی سرور</li>
            </ul>
          </div>
        </div>
      </section>

      {/* نوار اطمینان پایین صفحه */}
      <div className="rounded-2xl border border-[#E2E8F0] bg-[#F8FAFC] px-5 py-4 text-center text-xs font-medium text-[#475569]">
        <div className="flex flex-col items-center justify-center gap-2.5 sm:flex-row sm:flex-wrap sm:gap-8">
          <span>• حفظ کامل محرمانگی ایمیل و شماره تماس کاربران</span>
          <span>• قیمت و مهلت پایان مزایده با ساعت مرجع سرور</span>
          <span>• عدم نیاز به پرداخت آنلاین درون سامانه</span>
        </div>
      </div>
    </div>
  );
}
