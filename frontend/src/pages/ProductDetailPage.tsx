import { useEffect, useState } from "react";
import { AlertCircle, ArrowRight, Gavel, Lock, Pencil, ShieldCheck, Tag } from "lucide-react";
import { Link, useParams } from "react-router";

import { useAuth } from "@/app/auth-context";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { fetchProductDetail } from "@/lib/catalog";
import { HttpTransportError } from "@/lib/http";
import type { ProductDetail } from "@/mocks/catalogContracts";

function formatToman(amount: number): string {
  return `${amount.toLocaleString("fa-IR")} تومان`;
}

/**
 * صفحه جزئیات کالا (CAT-P02 — /products/:id).
 * منطبق با فیگما 70:1325، OP-CAT-05، DEC-05، DEC-26 (DTO امن فروشنده) و BR-14 (عدم برچسب دروغین فروخته‌شده).
 * پوشش کامل ۵ حالت: مهمان، مالک، خریدار، غیرفعال/بسته و ۴۰۴.
 */
export function ProductDetailPage() {
  const { id } = useParams();
  const { isAuthenticated } = useAuth();
  const productId = id && /^[1-9][0-9]*$/.test(id) ? Number(id) : null;

  const [detail, setDetail] = useState<ProductDetail | null>(null);
  const [loading, setLoading] = useState(productId !== null);
  const [notFound, setNotFound] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    if (productId === null) {
      return;
    }

    const targetId = productId;
    let active = true;

    async function loadDetail() {
      try {
        const data = await fetchProductDetail(targetId);
        if (!active) {
          return;
        }
        setDetail(data);
        setNotFound(false);
        setErrorMessage(null);
      } catch (err) {
        if (!active) {
          return;
        }
        if (err instanceof HttpTransportError && err.status === 404) {
          setNotFound(true);
        } else {
          setErrorMessage("دریافت اطلاعات کالا با خطا مواجه شد. لطفاً دوباره تلاش کنید.");
        }
      } finally {
        if (active) {
          setLoading(false);
        }
      }
    }

    void loadDetail();
    return () => {
      active = false;
    };
  }, [productId]);

  if (loading) {
    return (
      <section className="mx-auto w-full max-w-6xl py-8" aria-label="در حال بارگذاری جزئیات کالا">
        <div role="status" className="grid gap-6 lg:grid-cols-12">
          <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white pt-0 lg:col-span-8">
            <div className="aspect-[16/10] w-full animate-pulse bg-[#E2E8F0]" />
            <CardHeader className="space-y-3 pt-6">
              <div className="h-6 w-2/3 animate-pulse rounded bg-[#E2E8F0]" />
              <div className="h-4 w-full animate-pulse rounded bg-[#F1F5F9]" />
              <div className="h-4 w-4/5 animate-pulse rounded bg-[#F1F5F9]" />
            </CardHeader>
          </Card>
          <Card className="rounded-2xl border-[#E2E8F0] bg-white lg:col-span-4">
            <CardContent className="space-y-4 py-6">
              <div className="h-24 w-full animate-pulse rounded-xl bg-[#E2E8F0]" />
              <div className="h-11 w-full animate-pulse rounded-xl bg-[#E2E8F0]" />
            </CardContent>
          </Card>
        </div>
      </section>
    );
  }

  if (productId === null || notFound) {
    return (
      <section className="animate-page-enter mx-auto w-full max-w-2xl py-10" aria-labelledby="product-not-found-title">
        <Card className="rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
          <CardHeader className="flex flex-col items-center space-y-2 py-10 text-center">
            <AlertCircle className="size-8 text-[#0D47A1]" aria-hidden="true" />
            <CardTitle>
              <h1 id="product-not-found-title" className="text-xl font-bold text-[#0D2B59]">
                کالای درخواستی یافت نشد
              </h1>
            </CardTitle>
            <CardDescription className="mx-auto max-w-sm text-center text-sm text-[#64748B]">
              ممکن است شناسه کالا نامعتبر باشد یا این کالا در سامانه ثبت نشده باشد.
            </CardDescription>
            <div className="pt-3">
              <Button asChild variant="outline">
                <Link to="/products">بازگشت به کاتالوگ کالاها</Link>
              </Button>
            </div>
          </CardHeader>
        </Card>
      </section>
    );
  }

  if (errorMessage || !detail) {
    return (
      <section className="mx-auto w-full max-w-2xl py-10">
        <div
          role="alert"
          className="rounded-2xl border border-[#FECACA] bg-[#FEF2F2] px-5 py-4 text-center text-sm font-medium text-[#991B1B]"
        >
          {errorMessage ?? "دریافت اطلاعات کالا با خطا مواجه شد."}
        </div>
      </section>
    );
  }

  const isAuction = detail.sale_type === "AUCTION";
  const isAvailable = detail.is_available;
  const isOwner = isAuthenticated && detail.capabilities.is_owner;

  const panelClasses = !isAvailable
    ? "border-[#CBD5E1] bg-[#F8FAFC]"
    : isAuction
      ? "border-[#FDE68A] bg-[#FFFBEB]"
      : "border-[#A7F3D0] bg-[#ECFDF5]";

  const placeholderBg = !isAvailable
    ? "bg-[#F1F5F9]"
    : isAuction
      ? "bg-[#FFFBEB]"
      : "bg-[#ECFDF5]";

  return (
    <section
      className="animate-page-enter mx-auto w-full max-w-6xl space-y-5 py-4 sm:py-6"
      aria-labelledby="product-detail-heading"
    >
      {/* مسیر ناوبری (Breadcrumb) */}
      <nav
        aria-label="مسیر صفحه"
        className="flex flex-wrap items-center gap-1.5 text-xs font-medium text-[#64748B]"
      >
        <Link to="/products" className="inline-flex items-center gap-1 hover:text-[#0D47A1]">
          <ArrowRight className="size-3.5" aria-hidden="true" />
          کاتالوگ کالاها
        </Link>
        {detail.category ? (
          <>
            <span>/</span>
            <Link
              to={`/products?category=${encodeURIComponent(detail.category.slug)}`}
              className="hover:text-[#0D47A1]"
            >
              {detail.category.name}
            </Link>
          </>
        ) : null}
        <span>/</span>
        <span className="truncate font-semibold text-[#0D2B59]">{detail.title}</span>
      </nav>

      <div className="grid gap-6 lg:grid-cols-12 lg:items-start">
        {/* کارت اصلی جزئیات کالا (راست در RTL) */}
        <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white pt-0 pb-6 shadow-[0_12px_32px_rgba(13,43,89,0.06)] lg:col-span-8">
          <div className={`aspect-[16/10] w-full overflow-hidden ${placeholderBg}`}>
            {detail.image_url ? (
              <img
                src={detail.image_url}
                alt={detail.title}
                className="h-full w-full object-cover"
              />
            ) : (
              <div className="flex h-full w-full flex-col items-center justify-center gap-2 px-4 text-center">
                {isAuction ? (
                  <Gavel className="size-10 text-[#D97706]" aria-hidden="true" />
                ) : (
                  <Tag className="size-10 text-[#059669]" aria-hidden="true" />
                )}
                <span className="text-xs font-medium text-[#64748B]">
                  تصویر کالا (در صورت آپلود توسط فروشنده اینجا نمایش داده می‌شود)
                </span>
              </div>
            )}
          </div>

          <CardContent className="space-y-4 pt-6">
            <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
              <div className="flex flex-wrap items-center gap-2">
                {detail.category ? (
                  <span className="font-semibold text-[#475569]">
                    دسته‌بندی: {detail.category.name}
                  </span>
                ) : (
                  <span className="font-semibold text-[#64748B]">بدون دسته‌بندی</span>
                )}
                <span className="text-[#CBD5E1]">•</span>
                <span
                  className={
                    isAuction ? "font-bold text-[#B45309]" : "font-bold text-[#059669]"
                  }
                >
                  روش عرضه: {isAuction ? "مزایده آنلاین" : "فروش مستقیم"}
                </span>
              </div>

              {/* نمایش امن فروشنده (DEC-26) */}
              <span className="inline-flex items-center gap-1 rounded-full bg-[#F1F5F9] px-3 py-1 text-[11px] font-medium text-[#475569]">
                <ShieldCheck className="size-3.5 text-[#0D47A1]" aria-hidden="true" />
                فروشنده: {detail.seller.first_name} {detail.seller.last_name}
              </span>
            </div>

            <h1
              id="product-detail-heading"
              className="text-xl font-extrabold leading-snug tracking-tight text-[#0D2B59] sm:text-2xl"
            >
              {detail.title}
            </h1>

            <p className="whitespace-pre-line text-sm leading-7 text-[#334155]">
              {detail.description}
            </p>

            <div className="flex flex-wrap items-center gap-2 border-t border-[#F1F5F9] pt-4 text-xs text-[#64748B]">
              <span>
                وضعیت موجودی:{" "}
                <strong className={isAvailable ? "text-[#065F46]" : "text-[#475569]"}>
                  {isAvailable ? "موجود و فعال" : "غیرفعال برای معامله"}
                </strong>
              </span>
              <span>•</span>
              <span>کد کالا: {detail.id.toLocaleString("fa-IR")}</span>
              <span>•</span>
              <span>اطلاعات تماس خصوصی فروشنده نمایش داده نمی‌شود</span>
            </div>
          </CardContent>
        </Card>

        {/* پنل اقدام و قیمت (چپ در RTL) */}
        <aside className="space-y-4 lg:col-span-4">
          <Card className={`rounded-2xl border shadow-[0_8px_24px_rgba(13,43,89,0.05)] ${panelClasses}`}>
            <CardHeader className="space-y-3 pb-3">
              <div className="flex items-center justify-between gap-2">
                {!isAvailable ? (
                  <Badge className="border-[#CBD5E1] bg-white text-[#475569]">
                    غیرفعال برای معامله
                  </Badge>
                ) : isAuction ? (
                  <Badge className="border-[#FCD34D] bg-white text-[#92400E]">
                    مزایده آنلاین فعال
                  </Badge>
                ) : (
                  <Badge className="border-[#6EE7B7] bg-white text-[#065F46]">
                    موجود برای خرید مستقیم
                  </Badge>
                )}
              </div>

              <div className="rounded-xl border border-white/80 bg-white p-4">
                <p className="text-xs font-medium text-[#64748B]">
                  {isAuction ? "قیمت پایه مزایده (تومان)" : "قیمت ثابت کالا (تومان)"}
                </p>
                <p
                  className={
                    !isAvailable
                      ? "mt-1 text-2xl font-extrabold text-[#475569]"
                      : isAuction
                        ? "mt-1 text-2xl font-extrabold text-[#B45309]"
                        : "mt-1 text-2xl font-extrabold text-[#059669]"
                  }
                >
                  {formatToman(detail.price)}
                </p>
                <p className="mt-1.5 text-[11px] text-[#64748B]">
                  {isAuction
                    ? "زمان شروع و پایان مطابق زمان مرجع سرور در اسپرینت ۳ نمایش داده می‌شود."
                    : "بدون نیاز به مزایده • خرید مستقیم از فروشنده"}
                </p>
              </div>
            </CardHeader>

            <CardContent className="space-y-3">
              {/* حالت ۱: کالا غیرفعال / ناموجود (BR-14: هرگز برچسب دروغین فروخته‌شده نمایش داده نمی‌شود) */}
              {!isAvailable ? (
                <div
                  data-state="unavailable"
                  className="space-y-2 rounded-xl border border-[#CBD5E1] bg-white p-4 text-xs leading-6 text-[#475569]"
                >
                  <p className="flex items-center gap-1.5 font-bold text-[#334155]">
                    <Lock className="size-4" aria-hidden="true" />
                    کالای بسته / غیرفعال
                  </p>
                  <p>
                    این کالا در حال حاضر برای معامله فعال نیست و امکان ثبت سفارش یا پیشنهاد جدید
                    برای آن وجود ندارد.
                  </p>
                </div>
              ) : isOwner ? (
                /* حالت ۲: دید فروشنده / مالک کالا */
                <div
                  data-state="owner"
                  className="space-y-3 rounded-xl border border-[#BFDBFE] bg-white p-4"
                >
                  <p className="text-xs font-bold text-[#0D2B59]">دید فروشنده مالک کالا</p>
                  <p className="text-xs leading-6 text-[#475569]">
                    شما مالک این کالا هستید و امکان خرید یا ثبت پیشنهاد روی کالای خودتان را ندارید.
                  </p>
                  <Button
                    asChild
                    className="h-10 w-full rounded-xl bg-[#0D47A1] text-sm font-bold text-white hover:bg-[#0A3882]"
                  >
                    <Link
                      to={`/products/${detail.id}/edit`}
                      className="inline-flex items-center justify-center gap-1.5"
                    >
                      <Pencil className="size-4" aria-hidden="true" />
                      ویرایش کالا
                    </Link>
                  </Button>
                </div>
              ) : !isAuthenticated ? (
                /* حالت ۳: دید کاربر مهمان (واردنشده) */
                <div
                  data-state="guest"
                  className="space-y-3 rounded-xl border border-[#BFDBFE] bg-white p-4"
                >
                  <p className="text-xs font-bold text-[#0D2B59]">دید کاربر مهمان (واردنشده)</p>
                  <p className="text-xs leading-6 text-[#475569]">
                    اطلاعات عمومی کالا قابل مشاهده است. برای{" "}
                    {isAuction ? "ثبت پیشنهاد مزایده" : "ثبت سفارش خرید مستقیم"}، ابتدا وارد حساب
                    کاربری خود شوید.
                  </p>
                  <Button
                    asChild
                    className="h-10 w-full rounded-xl bg-[#0D47A1] text-sm font-bold text-white hover:bg-[#0A3882]"
                  >
                    <Link to="/login">ورود به حساب کاربری</Link>
                  </Button>
                </div>
              ) : (
                /* حالت ۴: دید خریدار واردشده + اسلات آماده برای اسپرینت ۳ */
                <div
                  data-state="buyer"
                  data-slot="sprint3-action-slot"
                  className="space-y-3 rounded-xl border border-white/80 bg-white p-4"
                >
                  <p className="text-xs font-bold text-[#0D2B59]">
                    {isAuction
                      ? "جایگاه ثبت پیشنهاد مزایده (اسپرینت ۳)"
                      : "جایگاه ورود به صفحه تأیید خرید مستقیم (اسپرینت ۳)"}
                  </p>
                  <p className="text-xs leading-6 text-[#475569]">
                    {isAuction
                      ? "فرم تعاملی ثبت پیشنهاد و تاریخچه پیشنهادها مطابق زمان مرجع سرور در اسپرینت ۳ فعال خواهد شد."
                      : "فرآیند تأیید نهایی و ثبت سفارش خرید مستقیم در اسپرینت ۳ فعال خواهد شد."}
                  </p>
                  <Button
                    type="button"
                    disabled
                    className={
                      isAuction
                        ? "h-10 w-full rounded-xl bg-[#F59E0B] text-xs font-bold text-[#0F172A] opacity-80 sm:text-sm"
                        : "h-10 w-full rounded-xl bg-[#059669] text-xs font-bold text-white opacity-80 sm:text-sm"
                    }
                  >
                    {isAuction ? "ثبت پیشنهاد مزایده" : "ادامه و تأیید خرید مستقیم"}
                  </Button>
                </div>
              )}
            </CardContent>
          </Card>
        </aside>
      </div>
    </section>
  );
}
