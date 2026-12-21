import { useCallback, useEffect, useState } from "react";
import { Lock, PackagePlus, Pencil, RefreshCw } from "lucide-react";
import { Link } from "react-router";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { fetchSellerProducts } from "@/lib/catalog";
import { HttpTransportError } from "@/lib/http";
import type { PaginationMeta, SellerProductItem } from "@/mocks/catalogContracts";

function formatToman(amount: number): string {
  return `${amount.toLocaleString("fa-IR")} تومان`;
}

/**
 * صفحه مدیریت کالاهای من (CAT-P05 — /seller/products).
 * منطبق با OP-CAT-04، DEC-06 (بدون دکمه حذف) و فلگ‌های قفل سرور.
 */
export function MyProductsPage() {
  const [items, setItems] = useState<SellerProductItem[]>([]);
  const [meta, setMeta] = useState<PaginationMeta | null>(null);
  const [page, setPage] = useState(1);
  const [reloadKey, setReloadKey] = useState(0);
  const [loading, setLoading] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const handlePageChange = useCallback((nextPage: number) => {
    setLoading(true);
    setErrorMessage(null);
    setPage(nextPage);
  }, []);

  const handleRetry = useCallback(() => {
    setLoading(true);
    setErrorMessage(null);
    setReloadKey((k) => k + 1);
  }, []);

  useEffect(() => {
    let active = true;
    async function loadProducts() {
      try {
        const response = await fetchSellerProducts(page);
        if (!active) {
          return;
        }
        setItems(response.data);
        setMeta(response.meta);
        setErrorMessage(null);
      } catch (err) {
        if (!active) {
          return;
        }
        if (err instanceof HttpTransportError) {
          if (err.status !== 401) {
            setErrorMessage("دریافت فهرست کالاهای شما با خطا مواجه شد.");
          }
        } else {
          setErrorMessage("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
        }
      } finally {
        if (active) {
          setLoading(false);
        }
      }
    }
    void loadProducts();
    return () => {
      active = false;
    };
  }, [page, reloadKey]);

  return (
    <section
      className="mx-auto w-full max-w-6xl space-y-6 py-4 sm:py-6"
      aria-labelledby="my-products-heading"
    >
      <header className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div className="space-y-1.5">
          <h1
            id="my-products-heading"
            className="text-2xl font-extrabold tracking-tight text-[#0D2B59] sm:text-3xl"
          >
            کالاهای من
          </h1>
          <p className="text-sm text-[#64748B]">
            مدیریت کالاهای ثبت‌شده، وضعیت معامله و ویرایش اطلاعات مجاز
          </p>
        </div>

        <Button
          asChild
          className="h-11 rounded-xl bg-[#0D47A1] px-5 text-sm font-bold text-white hover:bg-[#0A3882]"
        >
          <Link to="/products/new" className="inline-flex items-center gap-2">
            <PackagePlus className="size-4" aria-hidden="true" />
            ثبت کالای جدید
          </Link>
        </Button>
      </header>

      {errorMessage ? (
        <div
          role="alert"
          className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-[#FECACA] bg-[#FEF2F2] px-4 py-3.5 text-sm font-medium text-[#991B1B]"
        >
          <span>{errorMessage}</span>
          <Button
            type="button"
            variant="outline"
            size="sm"
            onClick={handleRetry}
            className="border-[#FECACA] bg-white text-[#991B1B] hover:bg-[#FEF2F2]"
          >
            <RefreshCw className="size-3.5" aria-hidden="true" />
            تلاش مجدد
          </Button>
        </div>
      ) : null}

      {loading ? (
        <Card className="rounded-2xl border-[#E2E8F0] bg-white">
          <CardContent className="py-12 text-center text-sm text-[#64748B]">
            در حال دریافت فهرست کالاهای شما...
          </CardContent>
        </Card>
      ) : !errorMessage && items.length === 0 ? (
        <Card className="rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
          <CardHeader className="flex flex-col items-center space-y-2 py-10 text-center">
            <CardTitle className="text-lg font-bold text-[#0D2B59]">
              شما هنوز کالایی ثبت نکرده‌اید
            </CardTitle>
            <CardDescription className="mx-auto max-w-md text-center text-sm text-[#64748B]">
              برای عرضه کالا به صورت فروش مستقیم یا مزایده آنلاین، از دکمه «ثبت کالای جدید» در
              بالا استفاده کنید.
            </CardDescription>
          </CardHeader>
        </Card>
      ) : (
        <div className="animate-page-enter grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {items.map((item) => {
            const hasLocks =
              item.edit_locks.sale_type_locked ||
              item.edit_locks.price_locked ||
              item.edit_locks.schedule_locked;

            return (
              <Card
                key={item.id}
                className="flex flex-col justify-between overflow-hidden rounded-2xl border-[#E2E8F0] bg-white pt-0 shadow-[0_4px_16px_rgba(13,43,89,0.04)]"
              >
                <div>
                  <div className="aspect-[16/10] w-full overflow-hidden bg-[#F1F5F9]">
                    {item.image_url ? (
                      <img
                        src={item.image_url}
                        alt={item.title}
                        className="h-full w-full object-cover"
                      />
                    ) : (
                      <div className="flex h-full w-full items-center justify-center text-xs font-medium text-[#64748B]">
                        بدون تصویر
                      </div>
                    )}
                  </div>

                  <CardHeader className="space-y-2.5 pt-6 pb-3">
                    <div className="flex flex-wrap items-center gap-1.5">
                      {item.sale_type === "DIRECT" ? (
                        <Badge className="border-[#A7F3D0] bg-[#ECFDF5] text-[#065F46]">
                          فروش مستقیم
                        </Badge>
                      ) : (
                        <Badge className="border-[#FDE68A] bg-[#FFFBEB] text-[#92400E]">
                          مزایده آنلاین
                        </Badge>
                      )}

                      <Badge
                        variant={item.is_available ? "secondary" : "outline"}
                        className={
                          item.is_available
                            ? "bg-[#E8EFFA] text-[#0D47A1]"
                            : "border-[#CBD5E1] text-[#64748B]"
                        }
                      >
                        {item.is_available ? "فعال" : "غیرفعال / تکمیل‌شده"}
                      </Badge>

                      {item.category ? (
                        <Badge variant="outline" className="border-[#E2E8F0] text-[#475569]">
                          {item.category.name}
                        </Badge>
                      ) : null}
                    </div>

                    <CardTitle className="line-clamp-2 text-base font-bold text-[#0D2B59]">
                      {item.title}
                    </CardTitle>

                    <p className="text-sm font-extrabold text-[#0D47A1]">
                      {formatToman(item.price)}
                    </p>

                    {hasLocks ? (
                      <p className="inline-flex items-center gap-1 text-xs font-medium text-[#92400E]">
                        <Lock className="size-3.5" aria-hidden="true" />
                        دارای فیلدهای قفل‌شده
                      </p>
                    ) : null}
                  </CardHeader>
                </div>

                <CardContent className="flex items-center gap-2 border-t border-[#F1F5F9] pt-4">
                  <Button
                    asChild
                    variant="outline"
                    className="flex-1 rounded-xl border-[#CBD5E1] text-xs font-bold text-[#0D2B59] hover:border-[#0D47A1] hover:bg-[#E8EFFA] hover:text-[#0D47A1]"
                  >
                    <Link
                      to={`/products/${item.id}/edit`}
                      className="inline-flex items-center justify-center gap-1.5"
                    >
                      <Pencil className="size-3.5" aria-hidden="true" />
                      ویرایش کالا
                    </Link>
                  </Button>

                  <Button
                    asChild
                    variant="ghost"
                    className="rounded-xl px-3 text-xs font-semibold text-[#475569] hover:text-[#0D2B59]"
                  >
                    <Link to={`/products/${item.id}`}>مشاهده</Link>
                  </Button>
                </CardContent>
              </Card>
            );
          })}
        </div>
      )}

      {meta && meta.total_pages > 1 ? (
        <div className="flex items-center justify-center gap-3 pt-2">
          <Button
            type="button"
            variant="outline"
            size="sm"
            disabled={page <= 1 || loading}
            onClick={() => handlePageChange(Math.max(1, page - 1))}
          >
            صفحه قبل
          </Button>
          <span className="text-xs font-semibold text-[#475569]">
            صفحه {page.toLocaleString("fa-IR")} از {meta.total_pages.toLocaleString("fa-IR")}
          </span>
          <Button
            type="button"
            variant="outline"
            size="sm"
            disabled={page >= meta.total_pages || loading}
            onClick={() => handlePageChange(page + 1)}
          >
            صفحه بعد
          </Button>
        </div>
      ) : null}
    </section>
  );
}
