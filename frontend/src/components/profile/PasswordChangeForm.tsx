import { useState } from "react";
import { useForm } from "react-hook-form";

import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { applyServerErrorEnvelope } from "@/lib/forms";
import { HttpTransportError, requestJson } from "@/lib/http";
import {
  ACCOUNTS_ENDPOINTS,
  type PasswordChangeData,
  type PasswordChangeRequest,
  type SuccessEnvelope,
} from "@/mocks/contracts";

/**
 * کامپوننت فرم تغییر گذرواژه (OP-ACC-07 — ACC-P04) در صفحه پروفایل.
 */
export function PasswordChangeForm() {
  const [successMessage, setSuccessMessage] = useState<string | null>(null);
  const [serverError, setServerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    reset,
    setError,
    formState: { errors, isSubmitting },
  } = useForm<PasswordChangeRequest>({
    defaultValues: {
      current_password: "",
      new_password: "",
      new_password_confirmation: "",
    },
  });

  const onSubmit = async (values: PasswordChangeRequest) => {
    setSuccessMessage(null);
    setServerError(null);
    try {
      await requestJson<SuccessEnvelope<PasswordChangeData>>(
        ACCOUNTS_ENDPOINTS.OP_ACC_07.path,
        {
          method: ACCOUNTS_ENDPOINTS.OP_ACC_07.method,
          body: JSON.stringify({
            current_password: values.current_password,
            new_password: values.new_password,
            new_password_confirmation: values.new_password_confirmation,
          }),
        },
      );
      reset();
      setSuccessMessage("گذرواژه با موفقیت تغییر یافت.");
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const message = applyServerErrorEnvelope(err.body, setError);
        setServerError(message ?? "تغییر گذرواژه انجام نشد. لطفاً اطلاعات را بررسی کنید.");
      } else {
        setServerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  return (
    <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
      <CardHeader className="border-b border-[#F1F5F9] pb-4">
        <CardTitle>
          <h2 className="text-lg font-bold tracking-tight text-[#0D2B59]">تغییر گذرواژه</h2>
        </CardTitle>
        <CardDescription className="text-sm text-[#64748B]">
          برای امنیت حساب کاربری، گذرواژه فعلی و گذرواژه جدید (حداقل ۸ کاراکتر) را وارد کنید.
        </CardDescription>
      </CardHeader>
      <CardContent className="px-6 pb-7 pt-6 sm:px-8">
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
          {successMessage ? (
            <div
              role="status"
              className="rounded-xl border border-[#A7F3D0] bg-[#ECFDF5] px-4 py-3 text-sm font-medium text-[#065F46]"
            >
              {successMessage}
            </div>
          ) : null}

          {serverError ? (
            <div
              role="alert"
              className="rounded-xl border border-[#FECACA] bg-[#FEF2F2] px-4 py-3 text-sm font-medium text-[#991B1B]"
            >
              {serverError}
            </div>
          ) : null}

          <div className="space-y-1.5">
            <label htmlFor="current_password" className="block text-sm font-semibold text-[#0D2B59]">
              گذرواژه فعلی
            </label>
            <input
              id="current_password"
              type="password"
              dir="ltr"
              autoComplete="current-password"
              aria-invalid={Boolean(errors.current_password)}
              className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
              {...register("current_password", {
                required: "گذرواژه فعلی الزامی است.",
              })}
            />
            {errors.current_password ? (
              <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                {errors.current_password.message}
              </p>
            ) : null}
          </div>

          <div className="grid gap-4 sm:grid-cols-2">
            <div className="space-y-1.5">
              <label htmlFor="new_password" className="block text-sm font-semibold text-[#0D2B59]">
                گذرواژه جدید
              </label>
              <input
                id="new_password"
                type="password"
                dir="ltr"
                autoComplete="new-password"
                aria-invalid={Boolean(errors.new_password)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("new_password", {
                  required: "گذرواژه جدید الزامی است.",
                  minLength: {
                    value: 8,
                    message: "گذرواژه جدید باید حداقل ۸ کاراکتر باشد.",
                  },
                })}
              />
              {errors.new_password ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.new_password.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="new_password_confirmation"
                className="block text-sm font-semibold text-[#0D2B59]"
              >
                تکرار گذرواژه جدید
              </label>
              <input
                id="new_password_confirmation"
                type="password"
                dir="ltr"
                autoComplete="new-password"
                aria-invalid={Boolean(errors.new_password_confirmation)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("new_password_confirmation", {
                  required: "تکرار گذرواژه جدید الزامی است.",
                  validate: (value, formValues) =>
                    value === formValues.new_password || "تکرار گذرواژه جدید مطابقت ندارد.",
                })}
              />
              {errors.new_password_confirmation ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.new_password_confirmation.message}
                </p>
              ) : null}
            </div>
          </div>

          <Button
            type="submit"
            className="h-10 rounded-xl bg-[#0D2B59] px-6 text-sm font-bold text-white shadow-sm transition-colors hover:bg-[#0D47A1]"
            disabled={isSubmitting}
          >
            {isSubmitting ? "در حال تغییر گذرواژه..." : "تغییر گذرواژه"}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
