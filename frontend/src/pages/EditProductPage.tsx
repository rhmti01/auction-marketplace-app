import { type ChangeEvent, useEffect, useMemo, useState } from "react";
import { useForm, useWatch } from "react-hook-form";
import { Lock, ShieldAlert, Upload, X } from "lucide-react";
import { Link, useNavigate, useParams } from "react-router";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { fetchCategories, fetchProductDetail, updateProduct } from "@/lib/catalog";
import { applyServerErrorEnvelope } from "@/lib/forms";
import { HttpTransportError } from "@/lib/http";
import { cn } from "@/lib/utils";
import {
  ALLOWED_IMAGE_MIME_TYPES,
  MAX_IMAGE_SIZE_BYTES,
  type Category,
  type ProductDetail,
  type SaleType,
} from "@/mocks/catalogContracts";

type EditProductFormValues = {
  title: string;
  description: string;
  price: string;
  category: string;
  sale_type: SaleType;
  image: File | null;
};

type LoadErrorKind = "not_found" | "permission_denied" | "generic";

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
 * صفحه ویرایش کالای مالک (CAT-P04 — /products/:id/edit).
 * منطبق با OP-CAT-05، OP-CAT-06، DEC-06 (بدون حذف)، DEC-07، DEC-08، BR-11 و BR-12.
 * فیلدهای قفل‌شده بر اساس فلگ‌های سرور به‌صورت بصری غیرفعال می‌شوند.
 */
export function EditProductPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const productId = id && /^[1-9][0-9]*$/.test(id) ? Number(id) : null;

  const [detail, setDetail] = useState<ProductDetail | null>(null);
  const [categories, setCategories] = useState<Category[]>([]);
  const [loading, setLoading] = useState(productId !== null);
  const [loadError, setLoadError] = useState<{ kind: LoadErrorKind; message: string } | null>(null);
  const [serverBannerError, setServerBannerError] = useState<string | null>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [removeExistingImage, setRemoveExistingImage] = useState(false);

  const previewUrl = useMemo(() => {
    if (!selectedFile) {
      return null;
    }
    return URL.createObjectURL(selectedFile);
  }, [selectedFile]);

  useEffect(() => {
    return () => {
      if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
      }
    };
  }, [previewUrl]);

  const {
    register,
    handleSubmit,
    reset,
    control,
    setValue,
    setError,
    clearErrors,
    formState: { errors, isSubmitting },
  } = useForm<EditProductFormValues>({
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
    if (productId === null) {
      return;
    }

    const targetId = productId;
    let active = true;

    async function loadData() {
      try {
        const [productData, categoryList] = await Promise.all([
          fetchProductDetail(targetId),
          fetchCategories().catch(() => [] as Category[]),
        ]);
        if (!active) {
          return;
        }
        if (!productData.capabilities.is_owner) {
          setLoadError({
            kind: "permission_denied",
            message: "شما اجازه ویرایش این کالا را ندارید.",
          });
          return;
        }
        setDetail(productData);
        setCategories(categoryList);
        reset({
          title: productData.title,
          description: productData.description,
          price: String(productData.price),
          category: productData.category ? String(productData.category.id) : "",
          sale_type: productData.sale_type,
          image: null,
        });
      } catch (err) {
        if (!active) {
          return;
        }
        if (err instanceof HttpTransportError) {
          if (err.status === 404) {
            setLoadError({ kind: "not_found", message: "کالای درخواستی یافت نشد." });
          } else if (err.status === 403) {
            setLoadError({
              kind: "permission_denied",
              message: "شما اجازه ویرایش این کالا را ندارید.",
            });
          } else if (err.status !== 401) {
            setLoadError({
              kind: "generic",
              message: "دریافت اطلاعات کالا با خطا مواجه شد.",
            });
          }
        } else {
          setLoadError({
            kind: "generic",
            message: "خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.",
          });
        }
      } finally {
        if (active) {
          setLoading(false);
        }
      }
    }

    void loadData();
    return () => {
      active = false;
    };
  }, [productId, reset]);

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

    setRemoveExistingImage(false);
    setSelectedFile(file);
    setValue("image", file, { shouldDirty: true });
  };

  const handleRemoveImage = () => {
    setSelectedFile(null);
    setValue("image", null);
    setRemoveExistingImage(true);
    clearErrors("image");
  };

  const onSubmit = async (values: EditProductFormValues) => {
    if (!detail || productId === null || isSubmitting) {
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

    const locks = detail.edit_locks;
    const parsedPrice = Number(values.price.trim());
    const parsedCategory = values.category.trim() ? Number(values.category.trim()) : null;

    try {
      await updateProduct(productId, {
        title: values.title,
        description: values.description,
        price: locks.price_locked ? undefined : parsedPrice,
        sale_type: locks.sale_type_locked ? undefined : values.sale_type,
        category: parsedCategory,
        image: values.image,
        remove_image: !values.image && removeExistingImage ? true : undefined,
      });

      void navigate("/seller/products", { replace: true });
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const message = applyServerErrorEnvelope(err.body, setError);
        if (err.status === 409) {
          setServerBannerError(
            message ?? "تعارض همزمانی: وضعیت کالا تغییر کرده است. لطفاً صفحه را بازنشانی کنید.",
          );
        } else if (err.status === 403) {
          setServerBannerError(message ?? "شما اجازه ویرایش این کالا را ندارید.");
        } else {
          setServerBannerError(message ?? "ذخیره تغییرات انجام نشد. لطفاً اطلاعات را بررسی کنید.");
        }
      } else {
        setServerBannerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  if (loading) {
    return (
      <section className="mx-auto w-full max-w-4xl py-8" aria-label="ویرایش کالا">
        <Card className="rounded-2xl border-[#E2E8F0] bg-white">
          <CardContent className="py-12 text-center text-sm text-[#64748B]">
            در حال دریافت اطلاعات کالا...
          </CardContent>
        </Card>
      </section>
    );
  }

  if (loadError || !detail) {
    return (
      <section className="mx-auto w-full max-w-2xl py-8" aria-label="خطا در بارگذاری کالا">
        <Card className="rounded-2xl border-[#FECACA] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
          <CardHeader className="items-center space-y-2 py-8 text-center">
            <ShieldAlert className="size-8 text-[#DC2626]" aria-hidden="true" />
            <CardTitle className="text-xl font-bold text-[#0D2B59]">
              {loadError?.kind === "permission_denied"
                ? "عدم دسترسی به ویرایش"
                : "کالا یافت نشد"}
            </CardTitle>
            <CardDescription className="text-sm text-[#991B1B]" role="alert">
              {loadError?.message ?? "کالای درخواستی یافت نشد."}
            </CardDescription>
            <div className="pt-3">
              <Button asChild variant="outline">
                <Link to="/seller/products">بازگشت به کالاهای من</Link>
              </Button>
            </div>
          </CardHeader>
        </Card>
      </section>
    );
  }

  const locks = detail.edit_locks;
  const anyLockActive = locks.sale_type_locked || locks.price_locked || locks.schedule_locked;
  const displayedImageUrl = previewUrl ?? (removeExistingImage ? null : detail.image_url);

  return (
    <section
      className="mx-auto w-full max-w-6xl space-y-6 py-4 sm:py-6"
      aria-labelledby="edit-product-heading"
    >
      <header className="space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <h1
            id="edit-product-heading"
            className="text-2xl font-extrabold tracking-tight text-[#0D2B59] sm:text-3xl"
          >
            ویرایش کالا
          </h1>
          <Badge variant="outline" className="border-[#CBD5E1] text-[#475569]">
            کد کالا: {detail.id.toLocaleString("fa-IR")}
          </Badge>
        </div>
        <p className="text-sm text-[#64748B]">
          فیلدهای مجاز را ویرایش کنید. فیلدهای قفل‌شده توسط سرور غیرقابل تغییر هستند.
        </p>
      </header>

      {anyLockActive ? (
        <div
          role="status"
          className="flex items-start gap-2.5 rounded-2xl border border-[#FDE68A] bg-[#FFFBEB] px-4 py-3 text-xs font-medium text-[#92400E] sm:text-sm"
        >
          <Lock className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
          <span>
            برخی فیلدها به دلیل ثبت سفارش، ثبت پیشنهاد یا شروع مزایده قفل شده‌اند و امکان تغییر
            آن‌ها وجود ندارد.
          </span>
        </div>
      ) : null}

      <form onSubmit={handleSubmit(onSubmit)} noValidate>
        <div className="grid gap-6 lg:grid-cols-12 lg:items-start">
          {/* ستون فرم اصلی */}
          <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)] lg:col-span-8">
            <CardContent className="space-y-5 p-6 sm:p-7">
              {/* روش فروش (قفل‌شونده بر اساس sale_type_locked) */}
              <fieldset className="space-y-2.5" disabled={locks.sale_type_locked}>
                <div className="flex items-center justify-between gap-2">
                  <legend className="text-sm font-bold text-[#0D2B59]">روش فروش *</legend>
                  {locks.sale_type_locked ? (
                    <span className="inline-flex items-center gap-1 rounded-full bg-[#FFFBEB] px-2.5 py-0.5 text-[11px] font-bold text-[#92400E]">
                      <Lock className="size-3" aria-hidden="true" />
                      قفل‌شده
                    </span>
                  ) : null}
                </div>

                <div className="grid gap-3 sm:grid-cols-2">
                  <label
                    className={cn(
                      "flex flex-col gap-1 rounded-xl border p-3.5 transition-colors",
                      locks.sale_type_locked ? "cursor-not-allowed opacity-75" : "cursor-pointer",
                      saleType === "DIRECT"
                        ? "border-[#059669] bg-[#ECFDF5] text-[#065F46]"
                        : "border-[#E2E8F0] bg-white text-[#475569]",
                    )}
                  >
                    <input
                      type="radio"
                      value="DIRECT"
                      disabled={locks.sale_type_locked}
                      className="sr-only"
                      {...register("sale_type")}
                    />
                    <span className="text-sm font-bold">فروش مستقیم (قیمت ثابت)</span>
                    <span className="text-xs opacity-90">فروش فوری با قیمت مقطوع</span>
                  </label>

                  <label
                    className={cn(
                      "flex flex-col gap-1 rounded-xl border p-3.5 transition-colors",
                      locks.sale_type_locked ? "cursor-not-allowed opacity-75" : "cursor-pointer",
                      saleType === "AUCTION"
                        ? "border-[#F59E0B] bg-[#FFFBEB] text-[#92400E]"
                        : "border-[#E2E8F0] bg-white text-[#475569]",
                    )}
                  >
                    <input
                      type="radio"
                      value="AUCTION"
                      disabled={locks.sale_type_locked}
                      className="sr-only"
                      {...register("sale_type")}
                    />
                    <span className="text-sm font-bold">مزایده آنلاین</span>
                    <span className="text-xs opacity-90">قیمت پایه و بازه زمانی مزایده</span>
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
                  aria-invalid={Boolean(errors.title)}
                  aria-describedby={errors.title ? "title-error" : undefined}
                  className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20"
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
                  aria-invalid={Boolean(errors.description)}
                  aria-describedby={errors.description ? "description-error" : undefined}
                  className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20"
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

              {/* دسته‌بندی و قیمت (قفل‌شونده بر اساس price_locked) */}
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="space-y-1.5">
                  <label htmlFor="category" className="block text-sm font-bold text-[#0D2B59]">
                    دسته‌بندی (اختیاری)
                  </label>
                  <select
                    id="category"
                    aria-invalid={Boolean(errors.category)}
                    aria-describedby={errors.category ? "category-error" : undefined}
                    className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20"
                    {...register("category")}
                  >
                    <option value="">بدون دسته‌بندی</option>
                    {categories.map((cat) => (
                      <option key={cat.id} value={String(cat.id)}>
                        {cat.name}
                      </option>
                    ))}
                  </select>
                  {errors.category ? (
                    <p id="category-error" className="text-xs font-medium text-[#DC2626]">
                      {errors.category.message}
                    </p>
                  ) : null}
                </div>

                <div className="space-y-1.5">
                  <div className="flex items-center justify-between gap-2">
                    <label htmlFor="price" className="block text-sm font-bold text-[#0D2B59]">
                      قیمت (تومان) *
                    </label>
                    {locks.price_locked ? (
                      <span className="inline-flex items-center gap-1 rounded-full bg-[#FFFBEB] px-2.5 py-0.5 text-[11px] font-bold text-[#92400E]">
                        <Lock className="size-3" aria-hidden="true" />
                        قفل‌شده
                      </span>
                    ) : null}
                  </div>
                  <input
                    id="price"
                    type="number"
                    inputMode="numeric"
                    min={1}
                    step={1}
                    disabled={locks.price_locked}
                    readOnly={locks.price_locked}
                    aria-invalid={Boolean(errors.price)}
                    aria-describedby={errors.price ? "price-error" : undefined}
                    className="w-full rounded-xl border border-[#CBD5E1] bg-white px-3.5 py-2.5 text-sm text-[#0F172A] outline-none focus:border-[#0D47A1] focus:ring-2 focus:ring-[#0D47A1]/20 disabled:cursor-not-allowed disabled:bg-[#F1F5F9] disabled:text-[#64748B]"
                    {...register("price", {
                      validate: (value) => {
                        if (locks.price_locked) {
                          return true;
                        }
                        if (!/^[1-9][0-9]*$/.test(value.trim())) {
                          return "قیمت باید عدد صحیح مثبت (بدون اعشار) باشد.";
                        }
                        return true;
                      },
                    })}
                  />
                  {locks.price_locked ? (
                    <p className="text-xs text-[#92400E]">
                      پس از شروع مزایده یا ثبت پیشنهاد یا سفارش، قیمت قابل تغییر نیست.
                    </p>
                  ) : null}
                  {errors.price ? (
                    <p id="price-error" className="text-xs font-medium text-[#DC2626]">
                      {errors.price.message}
                    </p>
                  ) : null}
                </div>
              </div>

              {/* اسلات زمان‌بندی مزایده (قفل‌شونده بر اساس schedule_locked) */}
              {saleType === "AUCTION" ? (
                <div
                  data-slot="auction-schedule-pb11"
                  className="space-y-2.5 rounded-xl border border-[#FDE68A] bg-[#FFFBEB] p-4"
                >
                  <div className="flex items-center justify-between gap-2">
                    <h2 className="text-sm font-bold text-[#92400E]">زمان‌بندی مزایده</h2>
                    {locks.schedule_locked ? (
                      <span className="inline-flex items-center gap-1 rounded-full bg-white px-2.5 py-0.5 text-[11px] font-bold text-[#92400E]">
                        <Lock className="size-3" aria-hidden="true" />
                        قفل‌شده
                      </span>
                    ) : null}
                  </div>
                  <p className="text-xs text-[#92400E]">
                    {locks.schedule_locked
                      ? "زمان‌بندی مزایده پس از شروع مزایده یا ثبت پیشنهاد قابل تغییر نیست."
                      : "ویرایش زمان‌بندی مزایده در اسپرینت ۳ (PB11) فعال خواهد شد."}
                  </p>
                </div>
              ) : null}

              {/* فروشنده (قفل دائمی BR-03) */}
              <div className="flex items-center justify-between rounded-xl border border-[#E2E8F0] bg-[#F8FAFC] px-4 py-2.5 text-xs text-[#475569]">
                <span>
                  فروشنده: {detail.seller.first_name} {detail.seller.last_name}
                </span>
                {locks.seller_locked ? (
                  <span className="inline-flex items-center gap-1 font-semibold text-[#64748B]">
                    <Lock className="size-3" aria-hidden="true" />
                    قفل‌شده
                  </span>
                ) : null}
              </div>

              {/* دکمه‌های عملیات (بدون دکمه حذف مطابق DEC-06) */}
              <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:items-center">
                <Button
                  type="submit"
                  disabled={isSubmitting}
                  className="h-11 rounded-xl bg-[#0D47A1] px-6 text-sm font-bold text-white hover:bg-[#0A3882] disabled:opacity-60"
                >
                  {isSubmitting ? "در حال ذخیره تغییرات..." : "ذخیره تغییرات"}
                </Button>
                <Button
                  type="button"
                  variant="outline"
                  asChild
                  className="h-11 rounded-xl border-[#CBD5E1] bg-white px-6 text-sm font-bold text-[#0D2B59] hover:bg-[#F8FAFC]"
                >
                  <Link to="/seller/products">بازگشت به کالاهای من</Link>
                </Button>
              </div>
            </CardContent>
          </Card>

          {/* ستون تصویر و خطاهای سرور */}
          <div className="space-y-4 lg:col-span-4">
            <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
              <CardHeader className="pb-3">
                <CardTitle>
                  <span className="text-base font-bold text-[#0D2B59]">تصویر کالا (اختیاری)</span>
                </CardTitle>
                <CardDescription className="text-xs text-[#64748B]">
                  فرمت‌های مجاز: JPEG، PNG، WebP • حداکثر حجم ۵ مگابایت
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-3">
                {displayedImageUrl ? (
                  <div className="space-y-2 rounded-xl border border-[#E2E8F0] bg-[#F8FAFC] p-3">
                    <img
                      src={displayedImageUrl}
                      alt={detail.title}
                      className="h-44 w-full rounded-lg object-cover"
                    />
                    <div className="flex items-center justify-between gap-2 text-xs text-[#475569]">
                      <span className="truncate font-medium">
                        {selectedFile ? selectedFile.name : "تصویر فعلی کالا"}
                      </span>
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

                <label
                  htmlFor="image"
                  className="flex cursor-pointer flex-col items-center justify-center gap-2 rounded-xl border border-dashed border-[#CBD5E1] bg-[#F8FAFC] px-4 py-5 text-center transition-colors hover:border-[#0D47A1] hover:bg-[#EFF6FF]/40"
                >
                  <Upload className="size-5 text-[#0D47A1]" aria-hidden="true" />
                  <span className="text-xs font-bold text-[#0D2B59]">
                    {displayedImageUrl ? "تغییر تصویر کالا" : "برای انتخاب تصویر کلیک کنید"}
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
