import { useEffect, useState } from "react";
import { useForm } from "react-hook-form";
import { Link, useNavigate } from "react-router";

import { BrandLogo } from "@/components/brand";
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
  type RegisterRequest,
  type SafeUser,
  type SessionStatusData,
  type SuccessEnvelope,
} from "@/mocks/contracts";

/**
 * صفحه ثبت‌نام مهمان (ACC-P01 — /register).
 * منطبق با OP-ACC-01، OP-ACC-02، DEC-02، DEC-21، DEC-22 و DEC-PWD-01.
 */
export function RegisterPage() {
  const navigate = useNavigate();
  const [checkingSession, setCheckingSession] = useState(true);
  const [serverBannerError, setServerBannerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    setError,
    formState: { errors, isSubmitting },
  } = useForm<RegisterRequest>({
    defaultValues: {
      first_name: "",
      last_name: "",
      email: "",
      phone_number: "",
      password: "",
      password_confirmation: "",
    },
  });

  useEffect(() => {
    let active = true;
    async function bootstrapCsrfAndCheckGuest() {
      try {
        const res = await requestJson<SuccessEnvelope<SessionStatusData>>(
          ACCOUNTS_ENDPOINTS.OP_ACC_01.path,
        );
        if (active && res.data.authenticated) {
          void navigate("/", { replace: true });
          return;
        }
      } catch {
        // در صورت خطای موقت شبکه، فرم ثبت‌نام همچنان قابل نمایش است
      } finally {
        if (active) {
          setCheckingSession(false);
        }
      }
    }
    void bootstrapCsrfAndCheckGuest();
    return () => {
      active = false;
    };
  }, [navigate]);

  const onSubmit = async (values: RegisterRequest) => {
    setServerBannerError(null);
    try {
      await requestJson<SuccessEnvelope<SafeUser>>(ACCOUNTS_ENDPOINTS.OP_ACC_02.path, {
        method: ACCOUNTS_ENDPOINTS.OP_ACC_02.method,
        body: JSON.stringify({
          first_name: values.first_name.trim(),
          last_name: values.last_name.trim(),
          email: values.email.trim().toLowerCase(),
          phone_number: values.phone_number,
          password: values.password,
          password_confirmation: values.password_confirmation,
        }),
      });

      // DEC-02: بدون ورود خودکار؛ هدایت به مسیر ورود
      void navigate("/login", { replace: true, state: { registered: true } });
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const message = applyServerErrorEnvelope(err.body, setError);
        setServerBannerError(message ?? "ثبت‌نام انجام نشد. لطفاً اطلاعات را بررسی کنید.");
      } else {
        setServerBannerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  if (checkingSession) {
    return (
      <section className="mx-auto w-full max-w-lg py-10" aria-label="ایجاد حساب کاربری">
        <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
          <CardHeader className="space-y-2 py-8 text-center">
            <CardTitle>
              <h1 className="text-2xl font-bold tracking-tight text-[#0D2B59]">
                ایجاد حساب کاربری
              </h1>
            </CardTitle>
            <CardDescription className="text-sm text-[#64748B]">
              در حال بررسی وضعیت نشست...
            </CardDescription>
          </CardHeader>
        </Card>
      </section>
    );
  }

  return (
    <section className="mx-auto w-full max-w-lg py-6 sm:py-10" aria-labelledby="register-heading">
      <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
        <CardHeader className="space-y-3 pb-4 pt-7 text-center">
          <div className="mx-auto flex items-center justify-center gap-2.5">
            <BrandLogo size={36} />
            <span className="text-base font-extrabold text-[#0D2B59]">مزایده نگار</span>
          </div>
          <CardTitle>
            <h1 id="register-heading" className="text-2xl font-bold tracking-tight text-[#0D2B59]">
              ایجاد حساب کاربری
            </h1>
          </CardTitle>
          <CardDescription className="text-sm leading-relaxed text-[#64748B]">
            برای شرکت در مزایده‌ها یا ثبت کالا، حساب کاربری خود را با ایمیل و شماره موبایل بسازید.
          </CardDescription>
        </CardHeader>
        <CardContent className="px-6 pb-8 pt-2 sm:px-8">
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            {serverBannerError ? (
              <div
                role="alert"
                className="rounded-xl border border-[#FECACA] bg-[#FEF2F2] px-4 py-3 text-sm font-medium text-[#991B1B]"
              >
                {serverBannerError}
              </div>
            ) : null}

            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-1.5">
                <label htmlFor="first_name" className="block text-sm font-semibold text-[#0D2B59]">
                  نام
                </label>
                <input
                  id="first_name"
                  type="text"
                  autoComplete="given-name"
                  aria-invalid={Boolean(errors.first_name)}
                  className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                  {...register("first_name", {
                    required: "نام الزامی است.",
                  })}
                />
                {errors.first_name ? (
                  <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                    {errors.first_name.message}
                  </p>
                ) : null}
              </div>

              <div className="space-y-1.5">
                <label htmlFor="last_name" className="block text-sm font-semibold text-[#0D2B59]">
                  نام خانوادگی
                </label>
                <input
                  id="last_name"
                  type="text"
                  autoComplete="family-name"
                  aria-invalid={Boolean(errors.last_name)}
                  className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                  {...register("last_name", {
                    required: "نام خانوادگی الزامی است.",
                  })}
                />
                {errors.last_name ? (
                  <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                    {errors.last_name.message}
                  </p>
                ) : null}
              </div>
            </div>

            <div className="space-y-1.5">
              <label htmlFor="email" className="block text-sm font-semibold text-[#0D2B59]">
                ایمیل
              </label>
              <input
                id="email"
                type="email"
                dir="ltr"
                autoComplete="email"
                placeholder="name@example.com"
                aria-invalid={Boolean(errors.email)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("email", {
                  required: "ایمیل الزامی است.",
                })}
              />
              {errors.email ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.email.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-1.5">
              <label htmlFor="phone_number" className="block text-sm font-semibold text-[#0D2B59]">
                شماره موبایل (۱۱ رقم)
              </label>
              <input
                id="phone_number"
                type="tel"
                dir="ltr"
                inputMode="numeric"
                autoComplete="tel"
                placeholder="09123456789"
                aria-invalid={Boolean(errors.phone_number)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("phone_number", {
                  required: "شماره موبایل الزامی است.",
                  pattern: {
                    value: /^[0-9]{11}$/,
                    message: "شماره موبایل باید دقیقاً ۱۱ رقم انگلیسی باشد.",
                  },
                })}
              />
              {errors.phone_number ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.phone_number.message}
                </p>
              ) : null}
            </div>

            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-1.5">
                <label htmlFor="password" className="block text-sm font-semibold text-[#0D2B59]">
                  گذرواژه
                </label>
                <input
                  id="password"
                  type="password"
                  dir="ltr"
                  autoComplete="new-password"
                  aria-invalid={Boolean(errors.password)}
                  className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                  {...register("password", {
                    required: "گذرواژه الزامی است.",
                    minLength: {
                      value: 8,
                      message: "گذرواژه باید حداقل ۸ کاراکتر باشد.",
                    },
                  })}
                />
                {errors.password ? (
                  <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                    {errors.password.message}
                  </p>
                ) : null}
              </div>

              <div className="space-y-1.5">
                <label
                  htmlFor="password_confirmation"
                  className="block text-sm font-semibold text-[#0D2B59]"
                >
                  تکرار گذرواژه
                </label>
                <input
                  id="password_confirmation"
                  type="password"
                  dir="ltr"
                  autoComplete="new-password"
                  aria-invalid={Boolean(errors.password_confirmation)}
                  className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                  {...register("password_confirmation", {
                    required: "تکرار گذرواژه الزامی است.",
                    validate: (value, formValues) =>
                      value === formValues.password || "تکرار گذرواژه با گذرواژه مطابقت ندارد.",
                  })}
                />
                {errors.password_confirmation ? (
                  <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                    {errors.password_confirmation.message}
                  </p>
                ) : null}
              </div>
            </div>

            <Button
              type="submit"
              className="mt-2 h-11 w-full rounded-xl bg-[#0D47A1] text-sm font-bold text-white shadow-sm transition-colors hover:bg-[#0A3882]"
              disabled={isSubmitting}
            >
              {isSubmitting ? "در حال ثبت‌نام..." : "ثبت‌نام"}
            </Button>

            <p className="pt-1 text-center text-sm text-[#64748B]">
              قبلاً ثبت‌نام کرده‌اید؟{" "}
              <Link
                to="/login"
                className="font-bold text-[#0D47A1] underline decoration-[#0D47A1]/40 underline-offset-4 transition-colors hover:text-[#0D2B59]"
              >
                ورود به حساب کاربری
              </Link>
            </p>
          </form>
        </CardContent>
      </Card>
    </section>
  );
}
