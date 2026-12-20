import { type ChangeEvent, useEffect, useMemo, useState } from "react";
import { useForm, useWatch } from "react-hook-form";
import { Upload, X } from "lucide-react";
import { Link, useNavigate } from "react-router";

import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { createProduct, fetchCategories } from "@/lib/catalog";
import { applyServerErrorEnvelope } from "@/lib/forms";
import { HttpTransportError } from "@/lib/http";
import { cn } from "@/lib/utils";
import {
  ALLOWED_IMAGE_MIME_TYPES,
  MAX_IMAGE_SIZE_BYTES,
  type Category,
  type SaleType,
} from "@/mocks/catalogContracts";

type CreateProductFormValues = {
  title: string;
  description: string;
  price: string;
  category: string;
  sale_type: SaleType;
  image: File | null;
};

function validateClientImageFile(file: File): string | null {
  if (!ALLOWED_IMAGE_MIME_TYPES.includes(file.type as (typeof ALLOWED_IMAGE_MIME_TYPES)[number])) {
    return "فرمت تصویر باید JPEG، PNG یا WebP باشد.";
  }
  if (file.size > MAX_IMAGE_SIZE_BYTES) {
    return "حجم تصویر نباید بیشتر از ۵ مگابایت باشد.";
  }
  return null;
}

/**
 * صفحه ثبت کالای جدید (CAT-P03 — /products/new).
 * منطبق با فیگما 70:1580، OP-CAT-01، OP-CAT-03، DEC-13، DEC-20، BR-03 و BR-22.
 * شامل اسلات آماده برای فیلدهای زمان‌بندی مزایده در اسپرینت ۳ (PB11).
 */
export function CreateProductPage() {
  const navigate = useNavigate();
  const [categories, setCategories] = useState<Category[]>([]);
  const [loadingCategories, setLoadingCategories] = useState(true);
  const [categoriesError, setCategoriesError] = useState<string | null>(null);
  const [serverBannerError, setServerBannerError] = useState<string | null>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  const previewUrl = useMemo(() => {
    if (!selectedFile) {
      return null;
    }
    return URL.createObjectURL(selectedFile);
  }, [selectedFile]);

  const {
    register,
    handleSubmit,
    control,
    setValue,
    setError,
    clearErrors,
    formState: { errors, isSubmitting },
  } = useForm<CreateProductFormValues>({
    defaultValues: {
      title: "",
      description: "",
      price: "",
      category: "",
      sale_type: "DIRECT",
      image: null,
    },
  });

  const saleType = useWatch({ control, name: "sale_type" });

  useEffect(() => {
    let active = true;
    async function loadCategories() {
      try {
        const items = await fetchCategories();
        if (active) {
          setCategories(items);
          setCategoriesError(null);
        }
      } catch {
        if (active) {
          setCategoriesError("دریافت فهرست دسته‌بندی‌ها با خطا مواجه شد؛ می‌توانید بدون دسته‌بندی ادامه دهید.");
        }
      } finally {
        if (active) {
          setLoadingCategories(false);
        }
      }
    }
    void loadCategories();
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    return () => {
      if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
      }
    };
  }, [previewUrl]);

  const handleImageChange = (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0] ?? null;
    clearErrors("image");

    if (!file) {
      setSelectedFile(null);
      setValue("image", null);
      return;
    }

    const imageError = validateClientImageFile(file);
    if (imageError) {
      setSelectedFile(null);
      setValue("image", null);
      setError("image", { type: "validate", message: imageError });
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
    setValue("image", file, { shouldDirty: true });
  };

  const handleRemoveImage = () => {
    setSelectedFile(null);
    setValue("image", null);
    clearErrors("image");
  };

  const onSubmit = async (values: CreateProductFormValues) => {
    if (isSubmitting) {
      return;
    }
    setServerBannerError(null);

    if (values.image) {
      const imageError = validateClientImageFile(values.image);
      if (imageError) {
        setError("image", { type: "validate", message: imageError });
        return;
      }
    }

    const parsedPrice = Number(values.price.trim());
    const parsedCategory = values.category.trim() ? Number(values.category.trim()) : null;

    try {
      const created = await createProduct({
        title: values.title,
        description: values.description,
        price: parsedPrice,
        sale_type: values.sale_type,
        category: parsedCategory,
        image: values.image,
      });

      void navigate(`/products/${created.id}`, { replace: true });
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const message = applyServerErrorEnvelope(err.body, setError);
        setServerBannerError(message ?? "ثبت کالا انجام نشد. لطفاً اطلاعات را بررسی کنید.");
      } else {
        setServerBannerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  return (
    <section
      className="mx-auto w-full max-w-6xl space-y-6 py-4 sm:py-6"
      aria-labelledby="create-product-heading"
    >
      <header className="space-y-2">
        <h1
          id="create-product-heading"
          className="text-2xl font-extrabold tracking-tight text-[#0D2B59] sm:text-3xl"
        >
          ثبت کالای جدید
        </h1>
        <p className="text-sm leading-relaxed text-[#64748B]">
          روش فروش را انتخاب کنید؛ اگر مزایده آنلاین را برگزینید، فیلدهای بازه زمانی به‌صورت پویا
          نمایش داده می‌شوند و کالا و مزایده به‌طور یکپارچه ثبت خواهند شد.
        </p>
      </header>

      <form onSubmit={handleSubmit(onSubmit)} noValidate>
        <div className="grid gap-6 lg:grid-cols-12 lg:items-start">
          {/* ستون فرم اصلی (راست در RTL) */}
          <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)] lg:col-span-8">
            <CardContent className="space-y-5 p-6 sm:p-7">
              {/* سوئیچ نوع فروش */}
              <fieldset className="space-y-2.5">
                <legend className="block text-sm font-bold text-[#0D2B59]">روش فروش *</legend>
                <div className="grid gap-3 sm:grid-cols-2">
                  <label
                    className={cn(
                      "flex cursor-pointer flex-col gap-1 rounded-xl border p-3.5 transition-colors",
                      saleType === "DIRECT"
                        ? "border-[#059669] bg-[#ECFDF5] text-[#065F46]"
                        : "border-[#E2E8F0] bg-white text-[#475569] hover:border-[#CBD5E1]",
                    )}
                  >
                    <input
                      type="radio"
                      value="DIRECT"
                      className="sr-only"
                      {...register("sale_type")}
                    />
                    <span className="text-sm font-bold">فروش مستقیم (قیمت ثابت)</span>
                    <span className="text-xs opacity-90">
                      فروش فوری با قیمت مقطوع بدون بازه زمانی
                    </span>
                  </label>

                  <label
                    className={cn(
                      "flex cursor-pointer flex-col gap-1 rounded-xl border p-3.5 transition-colors",
                      saleType === "AUCTION"
                        ? "border-[#F59E0B] bg-[#FFFBEB] text-[#92400E]"
                        : "border-[#E2E8F0] bg-white text-[#475569] hover:border-[#CBD5E1]",
                    )}
                  >
                    <input
                      type="radio"
                      value="AUCTION"
                      className="sr-only"
                      {...register("sale_type")}
                    />
                    <span className="text-sm font-bold">مزایده آنلاین</span>
                    <span className="text-xs opacity-90">
                      تعیین قیمت پایه و بازه زمانی شروع و پایان
                    </span>
                  </label>
                </div>
                {errors.sale_type ? (
                  <p className="text-xs font-medium text-[#DC2626]" role="alert">
                    {errors.sale_type.message}
                  </p>
                ) : null}
              </fieldset>

              {/* عنوان کالا */}
              <div className="space-y-1.5">
                <label htmlFor="title" className="block text-sm font-bold text-[#0D2B59]">
                  عنوان کالا * (حداکثر ۲۰۰ کاراکتر)
                </label>
                <input
                  id="title"
                  type="text"
                  maxLength={200}
                  placeholder="مثال: ساعت مچی مکانیکی سیکو ۵ اتوماتیک کلکسیونی"
                  aria-invalid={Boolean(errors.title)}
                  aria-describedby={errors.title ? "title-error" : undefined}
                  className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] transition-colors outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20"
                  {...register("title", {
                    validate: (value) => {
                      const trimmed = value.trim();
                      if (!trimmed) {
                        return "عنوان کالا الزامی است.";
                      }
                      if (trimmed.length > 200) {
                        return "عنوان کالا نباید بیشتر از ۲۰۰ کاراکتر باشد.";
                      }
                      return true;
                    },
                  })}
                />
                {errors.title ? (
                  <p id="title-error" className="text-xs font-medium text-[#DC2626]">
                    {errors.title.message}
                  </p>
                ) : null}
              </div>

              {/* توضیحات کالا */}
              <div className="space-y-1.5">
                <label htmlFor="description" className="block text-sm font-bold text-[#0D2B59]">
                  توضیحات کالا *
                </label>
                <textarea
                  id="description"
                  rows={4}
                  placeholder="مشخصات ظاهری، وضعیت سلامت، لوازم همراه و نکات تحویل کالا را بنویسید..."
                  aria-invalid={Boolean(errors.description)}
                  aria-describedby={errors.description ? "description-error" : undefined}
                  className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] transition-colors outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20"
                  {...register("description", {
                    validate: (value) =>
                      value.trim().length > 0 ? true : "توضیحات کالا الزامی است.",
                  })}
                />
                {errors.description ? (
                  <p id="description-error" className="text-xs font-medium text-[#DC2626]">
                    {errors.description.message}
                  </p>
                ) : null}
              </div>

              {/* دسته‌بندی (اختیاری) و قیمت (تومان) */}
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="space-y-1.5">
                  <label htmlFor="category" className="block text-sm font-bold text-[#0D2B59]">
                    دسته‌بندی (اختیاری)
                  </label>
                  <select
                    id="category"
                    disabled={loadingCategories}
                    aria-invalid={Boolean(errors.category)}
                    aria-describedby={errors.category ? "category-error" : undefined}
                    className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] transition-colors outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20 disabled:cursor-not-allowed disabled:bg-[#F1F5F9]"
                    {...register("category")}
                  >
                    <option value="">
                      {loadingCategories ? "در حال بارگذاری دسته‌بندی‌ها..." : "بدون دسته‌بندی"}
                    </option>
                    {categories.map((cat) => (
                      <option key={cat.id} value={String(cat.id)}>
                        {cat.name}
                      </option>
                    ))}
                  </select>
                  {categoriesError ? (
                    <p className="text-xs text-[#64748B]">{categoriesError}</p>
                  ) : null}
                  {errors.category ? (
                    <p id="category-error" className="text-xs font-medium text-[#DC2626]">
                      {errors.category.message}
                    </p>
                  ) : null}
                </div>

                <div className="space-y-1.5">
                  <label htmlFor="price" className="block text-sm font-bold text-[#0D2B59]">
                    {saleType === "AUCTION"
                      ? "قیمت پایه مزایده (تومان) *"
                      : "قیمت فروش مستقیم (تومان) *"}
                  </label>
                  <input
                    id="price"
                    type="number"
                    inputMode="numeric"
                    min={1}
                    step={1}
                    placeholder="مثال: ۱۲۵۰۰۰۰۰"
                    aria-invalid={Boolean(errors.price)}
                    aria-describedby={errors.price ? "price-error" : undefined}
                    className={cn(
                      "w-full rounded-xl border bg-white px-3.5 py-2.5 text-sm text-[#0F172A] transition-colors outline-none focus:ring-2",
                      saleType === "AUCTION"
                        ? "border-[#FCD34D] bg-[#FFFBEB]/40 focus:border-[#F59E0B] focus:ring-[#F59E0B]/20"
                        : "border-[#CBD5E1] focus:border-[#0D47A1] focus:ring-[#0D47A1]/20",
                    )}
                    {...register("price", {
                      validate: (value) => {
                        const trimmed = value.trim();
                        if (!/^[1-9][0-9]*$/.test(trimmed)) {
                          return "قیمت باید عدد صحیح مثبت (بدون اعشار) باشد.";
                        }
                        return true;
                      },
                    })}
                  />
                  {errors.price ? (
                    <p id="price-error" className="text-xs font-medium text-[#DC2626]">
                      {errors.price.message}
                    </p>
                  ) : null}
                </div>
              </div>

              {/* اسلات آماده برای زمان‌بندی مزایده در اسپرینت ۳ (PB11) */}
              {saleType === "AUCTION" ? (
                <div
                  data-slot="auction-schedule-pb11"
                  className="space-y-3 rounded-xl border border-[#FDE68A] bg-[#FFFBEB] p-4"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h2 className="text-sm font-bold text-[#92400E]">
                      زمان‌بندی مزایده (فقط در حالت مزایده آنلاین نمایش داده می‌شود)
                    </h2>
                    <span className="rounded-full bg-white/80 px-2.5 py-0.5 text-[11px] font-semibold text-[#92400E]">
                      فعال‌سازی در اسپرینت ۳ (PB11)
                    </span>
                  </div>
                  <div className="grid gap-3 sm:grid-cols-2">
                    <div className="space-y-1">
                      <label htmlFor="auction_start_slot" className="block text-xs font-semibold text-[#92400E]">
                        زمان شروع مزایده
                      </label>
                      <input
                        id="auction_start_slot"
                        type="text"
                        disabled
                        placeholder="انتخاب تاریخ و ساعت شروع (اسپرینت ۳)"
                        className="w-full cursor-not-allowed rounded-lg border border-[#FDE68A] bg-white/70 px-3 py-2 text-xs text-[#64748B]"
                      />
                    </div>
                    <div className="space-y-1">
                      <label htmlFor="auction_end_slot" className="block text-xs font-semibold text-[#92400E]">
                        زمان پایان مزایده
                      </label>
                      <input
                        id="auction_end_slot"
                        type="text"
                        disabled
                        placeholder="انتخاب تاریخ و ساعت پایان (اسپرینت ۳)"
                        className="w-full cursor-not-allowed rounded-lg border border-[#FDE68A] bg-white/70 px-3 py-2 text-xs text-[#64748B]"
                      />
                    </div>
                  </div>
                  <p className="text-xs text-[#92400E]">
                    ثبت کالای مزایده‌ای پس از فعال‌سازی ایجاد اتمیک مزایده در اسپرینت ۳ (PB11) فعال
                    خواهد شد. در حال حاضر برای ثبت کالا، روش «فروش مستقیم» را انتخاب کنید.
                  </p>
                </div>
              ) : null}

              {/* دکمه‌های عملیات */}
              <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:items-center">
                <Button
                  type="submit"
                  disabled={isSubmitting}
                  className="h-11 rounded-xl bg-[#0D47A1] px-6 text-sm font-bold text-white transition-colors hover:bg-[#0A3882] disabled:opacity-60"
                >
                  {isSubmitting ? "در حال ثبت کالا..." : "ثبت و انتشار کالا"}
                </Button>
                <Button
                  type="button"
                  variant="outline"
                  asChild
                  className="h-11 rounded-xl border-[#CBD5E1] bg-white px-6 text-sm font-bold text-[#0D2B59] hover:bg-[#F8FAFC]"
                >
                  <Link to="/">انصراف</Link>
                </Button>
              </div>
            </CardContent>
          </Card>

          {/* ستون تصویر و پیام خطای فرم (چپ در RTL) */}
          <div className="space-y-4 lg:col-span-4">
            <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
              <CardHeader className="pb-3">
                <CardTitle>
                  <span className="text-base font-bold text-[#0D2B59]">تصویر کالا (اختیاری)</span>
                </CardTitle>
                <CardDescription className="text-xs text-[#64748B]">
                  اختیاری • فایل تصویر توسط سرور بررسی و تایید می‌شود.
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-3">
                <label
                  htmlFor="image"
                  className="flex cursor-pointer flex-col items-center justify-center gap-2 rounded-xl border border-dashed border-[#CBD5E1] bg-[#F8FAFC] px-4 py-6 text-center transition-colors hover:border-[#0D47A1] hover:bg-[#EFF6FF]/40"
                >
                  <Upload className="size-6 text-[#0D47A1]" aria-hidden="true" />
                  <span className="text-sm font-bold text-[#0D2B59]">
                    برای انتخاب تصویر کلیک کنید
                  </span>
                  <span className="text-xs leading-5 text-[#64748B]">
                    فرمت‌های مجاز: JPEG، PNG، WebP • حداکثر حجم ۵ مگابایت
                  </span>
                  <input
                    id="image"
                    type="file"
                    accept="image/jpeg,image/png,image/webp"
                    aria-invalid={Boolean(errors.image)}
                    aria-describedby={errors.image ? "image-error" : undefined}
                    className="sr-only"
                    onChange={handleImageChange}
                  />
                </label>

                {previewUrl && selectedFile ? (
                  <div className="space-y-2 rounded-xl border border-[#E2E8F0] bg-[#F8FAFC] p-3">
                    <img
                      src={previewUrl}
                      alt={`پیش‌نمایش ${selectedFile.name}`}
                      className="h-44 w-full rounded-lg object-cover"
                    />
                    <div className="flex items-center justify-between gap-2 text-xs text-[#475569]">
                      <span className="truncate font-medium">{selectedFile.name}</span>
                      <button
                        type="button"
                        onClick={handleRemoveImage}
                        className="inline-flex items-center gap-1 rounded-md px-2 py-1 font-semibold text-[#DC2626] hover:bg-[#FEF2F2]"
                      >
                        <X className="size-3.5" aria-hidden="true" />
                        حذف تصویر
                      </button>
                    </div>
                  </div>
                ) : null}

                {errors.image ? (
                  <p id="image-error" className="text-xs font-medium text-[#DC2626]" role="alert">
                    {errors.image.message}
                  </p>
                ) : null}
              </CardContent>
            </Card>

            {serverBannerError ? (
              <div
                role="alert"
                className="rounded-2xl border border-[#FECACA] bg-[#FEF2F2] px-4 py-3.5 text-sm font-medium text-[#991B1B]"
              >
                {serverBannerError}
              </div>
            ) : null}
          </div>
        </div>
      </form>
    </section>
  );
}
