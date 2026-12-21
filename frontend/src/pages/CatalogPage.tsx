import { type FormEvent, useCallback, useEffect, useState } from "react";
import { RefreshCw, Search } from "lucide-react";
import { useSearchParams } from "react-router";

import { CatalogSkeleton, EmptyCatalogState, ProductCard } from "@/components/catalog";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Select } from "@/components/ui/select";
import { requestJson } from "@/lib/http";
import { cn } from "@/lib/utils";
import {
  CATALOG_ENDPOINTS,
  DEFAULT_CATALOG_PAGE_SIZE,
  type Category,
  type PaginatedSuccessEnvelope,
  type PaginationMeta,
  type ProductCard as ProductCardDto,
} from "@/mocks/catalogContracts";
import type { SuccessEnvelope } from "@/mocks/contracts";

function parsePageParam(raw: string | null): number {
  if (!raw || !/^[1-9][0-9]*$/.test(raw)) {
    return 1;
  }
  return Number(raw);
}

/**
 * صفحه کاتالوگ عمومی، جستجو، فیلتر دسته‌بندی و حالت خالی (CAT-P01 / CAT-P07).
 * منطبق با فیگما 70:1130، OP-CAT-01، OP-CAT-02، DEC-15، DEC-27 و AC-09.
 */
export function CatalogPage() {
  const [searchParams, setSearchParams] = useSearchParams();

  const urlSearch = (searchParams.get("search") ?? "").trim();
  const urlCategory = (searchParams.get("category") ?? "").trim();
  const urlPage = parsePageParam(searchParams.get("page"));

  const [searchInput, setSearchInput] = useState(urlSearch);
  const [categories, setCategories] = useState<Category[]>([]);
  const [products, setProducts] = useState<ProductCardDto[]>([]);
  const [meta, setMeta] = useState<PaginationMeta | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [reloadKey, setReloadKey] = useState(0);

  const hasFilters = Boolean(urlSearch || urlCategory);

  const updateQueryParams = useCallback(
    (next: { search?: string; category?: string; page?: number }) => {
      const params = new URLSearchParams();
      const nextSearch = (next.search ?? "").trim();
      const nextCategory = (next.category ?? "").trim();
      const nextPage = next.page ?? 1;

      if (nextSearch) {
        params.set("search", nextSearch);
      }
      if (nextCategory) {
        params.set("category", nextCategory);
      }
      if (nextPage > 1) {
        params.set("page", String(nextPage));
      }

      setLoading(true);
      setErrorMessage(null);
      setSearchParams(params);
    },
    [setSearchParams],
  );

  // بارگذاری فهرست دسته‌بندی‌ها (OP-CAT-01)
  useEffect(() => {
    let active = true;
    async function loadCategories() {
      try {
        const res = await requestJson<SuccessEnvelope<Category[]>>(
          CATALOG_ENDPOINTS.OP_CAT_01.path,
          { method: CATALOG_ENDPOINTS.OP_CAT_01.method },
        );
        if (active && Array.isArray(res.data)) {
          setCategories(res.data);
        }
      } catch {
        // فیلتر دسته‌بندی اختیاری است؛ در صورت خطا، کاتالوگ همچنان قابل نمایش می‌ماند
      }
    }
    void loadCategories();
    return () => {
      active = false;
    };
  }, []);

  // بارگذاری کالاهای کاتالوگ مطابق پارامترهای URL (OP-CAT-02)
  useEffect(() => {
    let active = true;
    async function loadProducts() {
      const apiParams = new URLSearchParams({
        page: String(urlPage),
        page_size: String(DEFAULT_CATALOG_PAGE_SIZE),
      });
      if (urlSearch) {
        apiParams.set("search", urlSearch);
      }
      if (urlCategory) {
        apiParams.set("category", urlCategory);
      }

      try {
        const res = await requestJson<PaginatedSuccessEnvelope<ProductCardDto>>(
          `${CATALOG_ENDPOINTS.OP_CAT_02.path}?${apiParams.toString()}`,
          { method: CATALOG_ENDPOINTS.OP_CAT_02.method },
        );
        if (!active) {
          return;
        }
        setProducts(Array.isArray(res.data) ? res.data : []);
        setMeta(res.meta);
        setErrorMessage(null);
      } catch {
        if (!active) {
          return;
        }
        setErrorMessage("دریافت فهرست کالاها با خطا مواجه شد. لطفاً دوباره تلاش کنید.");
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
  }, [urlSearch, urlCategory, urlPage, reloadKey]);

  const handleSearchSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    updateQueryParams({
      search: searchInput,
      category: urlCategory,
      page: 1,
    });
  };

  const handleCategorySelect = (slug: string) => {
    updateQueryParams({
      search: searchInput,
      category: slug,
      page: 1,
    });
  };

  const handleResetFilters = () => {
    setSearchInput("");
    updateQueryParams({ search: "", category: "", page: 1 });
  };

  const handleRetry = () => {
    setLoading(true);
    setErrorMessage(null);
    setReloadKey((k) => k + 1);
  };

  const handlePageChange = (nextPage: number) => {
    updateQueryParams({
      search: urlSearch,
      category: urlCategory,
      page: nextPage,
    });
  };

  return (
    <section
      className="mx-auto w-full max-w-6xl space-y-6 py-4 sm:py-6"
      aria-labelledby="catalog-heading"
    >
      {/* بنر معرفی کوتاه بالای صفحه کاتالوگ */}
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div className="space-y-1.5">
          <h1
            id="catalog-heading"
            className="text-2xl font-extrabold tracking-tight text-[#0D2B59] sm:text-3xl"
          >
            کاتالوگ کالاها
          </h1>
          <p className="text-xs leading-relaxed text-[#64748B] sm:text-sm">
            کالاهای ثبت‌شده را بر اساس عنوان جستجو کنید و هم‌زمان با دسته‌بندی فیلتر نمایید.
            فروش مستقیم با رنگ سبز و مزایده آنلاین با رنگ زرد مشخص شده‌اند.
          </p>
        </div>

        {meta ? (
          <Badge className="w-fit shrink-0 border-[#BFDBFE] bg-[#E8EFFA] px-3.5 py-1.5 text-xs font-bold text-[#0D47A1]">
            {meta.total_items.toLocaleString("fa-IR")} کالای موجود برای معامله
          </Badge>
        ) : null}
      </div>

      {/* نوار جستجو و فیلتر دسته‌بندی */}
      <div className="space-y-3 rounded-2xl border border-[#E2E8F0] bg-white p-4 shadow-[0_4px_16px_rgba(13,43,89,0.04)] sm:p-5">
        <form onSubmit={handleSearchSubmit} className="flex flex-col gap-3 md:flex-row md:items-center">
          <div className="relative flex-1">
            <Search
              className="pointer-events-none absolute top-1/2 right-3.5 size-4 -translate-y-1/2 text-[#64748B]"
              aria-hidden="true"
            />
            <Input
              type="search"
              aria-label="جستجو بر اساس عنوان کالا"
              value={searchInput}
              onChange={(event) => setSearchInput(event.target.value)}
              maxLength={200}
              placeholder="جستجو بر اساس عنوان کالا، مثلاً دوربین آنالوگ، ساعت مچی، گیتار..."
              className="pr-10 pl-3.5"
            />
          </div>

          <div className="w-full md:w-56">
            <Select
              aria-label="فیلتر دسته‌بندی"
              value={urlCategory}
              onValueChange={handleCategorySelect}
              placeholder="همه دسته‌بندی‌ها"
              options={[
                { value: "", label: "همه دسته‌بندی‌ها" },
                ...categories.map((cat) => ({ value: cat.slug, label: cat.name })),
              ]}
            />
          </div>

          <div className="flex items-center gap-2">
            <Button
              type="submit"
              className="h-11 flex-1 rounded-xl bg-[#0D47A1] px-6 text-sm font-bold text-white hover:bg-[#0A3882] md:flex-none"
            >
              جستجو
            </Button>
            {hasFilters ? (
              <Button
                type="button"
                variant="outline"
                onClick={handleResetFilters}
                className="h-11 rounded-xl border-[#CBD5E1] px-4 text-xs font-bold text-[#0D2B59] hover:bg-[#F8FAFC] sm:text-sm"
              >
                پاک کردن فیلترها
              </Button>
            ) : null}
          </div>
        </form>

        {/* چیپ‌های دسته‌بندی */}
        {categories.length > 0 ? (
          <div
            role="group"
            aria-label="انتخاب سریع دسته‌بندی"
            className="flex flex-wrap items-center gap-2 pt-1"
          >
            <button
              type="button"
              onClick={() => handleCategorySelect("")}
              className={cn(
                "rounded-full border px-3.5 py-1.5 text-xs font-bold transition-colors",
                !urlCategory
                  ? "border-[#0D47A1] bg-[#E8EFFA] text-[#0D47A1]"
                  : "border-[#E2E8F0] bg-white text-[#475569] hover:border-[#CBD5E1] hover:text-[#0D2B59]",
              )}
            >
              همه دسته‌بندی‌ها
            </button>
            {categories.map((cat) => {
              const isSelected = urlCategory === cat.slug;
              return (
                <button
                  key={cat.id}
                  type="button"
                  onClick={() => handleCategorySelect(cat.slug)}
                  className={cn(
                    "rounded-full border px-3.5 py-1.5 text-xs font-bold transition-colors",
                    isSelected
                      ? "border-[#0D47A1] bg-[#E8EFFA] text-[#0D47A1]"
                      : "border-[#E2E8F0] bg-white text-[#475569] hover:border-[#CBD5E1] hover:text-[#0D2B59]",
                  )}
                >
                  {cat.name}
                </button>
              );
            })}
          </div>
        ) : null}
      </div>

      {/* وضعیت خطا */}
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

      {/* وضعیت لودینگ، خالی یا گرید کالاها */}
      <div className="min-h-[24rem]">
        {loading ? (
          <div className="animate-page-enter">
            <CatalogSkeleton count={4} />
          </div>
        ) : !errorMessage && products.length === 0 ? (
          <div className="animate-page-enter">
            <EmptyCatalogState hasFilters={hasFilters} onResetFilters={handleResetFilters} />
          </div>
        ) : !errorMessage ? (
          <div
            key={`${urlSearch}|${urlCategory}|${urlPage}`}
            className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4"
          >
            {products.map((product, index) => (
              <div
                key={product.id}
                className="animate-card-enter h-full"
                style={{ animationDelay: `${Math.min(index, 8) * 35}ms` }}
              >
                <ProductCard product={product} />
              </div>
            ))}
          </div>
        ) : null}
      </div>

      {/* صفحه‌بندی (DEC-27: ۱۲ آیتم در هر صفحه) */}
      {!loading && meta && meta.total_pages > 1 ? (
        <nav
          aria-label="صفحه‌بندی کاتالوگ"
          className="flex items-center justify-center gap-3 pt-2"
        >
          <Button
            type="button"
            variant="outline"
            size="sm"
            disabled={urlPage <= 1}
            onClick={() => handlePageChange(Math.max(1, urlPage - 1))}
          >
            صفحه قبل
          </Button>
          <span className="text-xs font-semibold text-[#475569]">
            صفحه {urlPage.toLocaleString("fa-IR")} از {meta.total_pages.toLocaleString("fa-IR")}
          </span>
          <Button
            type="button"
            variant="outline"
            size="sm"
            disabled={urlPage >= meta.total_pages}
            onClick={() => handlePageChange(urlPage + 1)}
          >
            صفحه بعد
          </Button>
        </nav>
      ) : null}
    </section>
  );
}
