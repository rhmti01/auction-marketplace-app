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
    <Card>
      <CardHeader>
        <CardTitle>
          <h2 className="text-lg font-semibold tracking-tight">تغییر گذرواژه</h2>
        </CardTitle>
        <CardDescription>
          برای امنیت حساب کاربری، گذرواژه فعلی و گذرواژه جدید (حداقل ۸ کاراکتر) را وارد کنید.
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
          {successMessage ? (
            <div
              role="status"
              className="border-primary/30 bg-primary/10 text-foreground rounded-md border px-3 py-2 text-sm"
            >
              {successMessage}
            </div>
          ) : null}

          {serverError ? (
            <div
              role="alert"
              className="border-destructive/50 bg-destructive/10 text-destructive rounded-md border px-3 py-2 text-sm"
            >
              {serverError}
            </div>
          ) : null}

          <div className="space-y-1.5">
            <label htmlFor="current_password" className="block text-sm font-medium">
              گذرواژه فعلی
            </label>
            <input
              id="current_password"
              type="password"
              dir="ltr"
              autoComplete="current-password"
              aria-invalid={Boolean(errors.current_password)}
              className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
              {...register("current_password", {
                required: "گذرواژه فعلی الزامی است.",
              })}
            />
            {errors.current_password ? (
              <p role="alert" className="text-destructive text-xs">
                {errors.current_password.message}
              </p>
            ) : null}
          </div>

          <div className="space-y-1.5">
            <label htmlFor="new_password" className="block text-sm font-medium">
              گذرواژه جدید
            </label>
            <input
              id="new_password"
              type="password"
              dir="ltr"
              autoComplete="new-password"
              aria-invalid={Boolean(errors.new_password)}
              className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
              {...register("new_password", {
                required: "گذرواژه جدید الزامی است.",
                minLength: {
                  value: 8,
                  message: "گذرواژه جدید باید حداقل ۸ کاراکتر باشد.",
                },
              })}
            />
            {errors.new_password ? (
              <p role="alert" className="text-destructive text-xs">
                {errors.new_password.message}
              </p>
            ) : null}
          </div>

          <div className="space-y-1.5">
            <label htmlFor="new_password_confirmation" className="block text-sm font-medium">
              تکرار گذرواژه جدید
            </label>
            <input
              id="new_password_confirmation"
              type="password"
              dir="ltr"
              autoComplete="new-password"
              aria-invalid={Boolean(errors.new_password_confirmation)}
              className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
              {...register("new_password_confirmation", {
                required: "تکرار گذرواژه جدید الزامی است.",
                validate: (value, formValues) =>
                  value === formValues.new_password || "تکرار گذرواژه جدید مطابقت ندارد.",
              })}
            />
            {errors.new_password_confirmation ? (
              <p role="alert" className="text-destructive text-xs">
                {errors.new_password_confirmation.message}
              </p>
            ) : null}
          </div>

          <Button type="submit" disabled={isSubmitting}>
            {isSubmitting ? "در حال تغییر گذرواژه..." : "تغییر گذرواژه"}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
