import { useEffect, useState } from "react";
import { useForm } from "react-hook-form";
import { Link, useNavigate } from "react-router";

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
      <section className="mx-auto w-full max-w-md py-6" aria-label="ایجاد حساب کاربری">
        <Card>
          <CardHeader>
            <CardTitle>
              <h1 className="text-xl font-semibold tracking-tight">ایجاد حساب کاربری</h1>
            </CardTitle>
            <CardDescription>در حال بررسی وضعیت نشست...</CardDescription>
          </CardHeader>
        </Card>
      </section>
    );
  }

  return (
    <section className="mx-auto w-full max-w-md py-4" aria-labelledby="register-heading">
      <Card>
        <CardHeader>
          <CardTitle>
            <h1 id="register-heading" className="text-xl font-semibold tracking-tight">
              ایجاد حساب کاربری
            </h1>
          </CardTitle>
          <CardDescription>
            برای شرکت در مزایده‌ها یا ثبت کالا، حساب کاربری خود را با ایمیل و شماره موبایل بسازید.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            {serverBannerError ? (
              <div
                role="alert"
                className="border-destructive/50 bg-destructive/10 text-destructive rounded-md border px-3 py-2 text-sm"
              >
                {serverBannerError}
              </div>
            ) : null}

            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-1.5">
                <label htmlFor="first_name" className="block text-sm font-medium">
                  نام
                </label>
                <input
                  id="first_name"
                  type="text"
                  autoComplete="given-name"
                  aria-invalid={Boolean(errors.first_name)}
                  className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-sm outline-none focus-visible:ring-2"
                  {...register("first_name", {
                    required: "نام الزامی است.",
                  })}
                />
                {errors.first_name ? (
                  <p role="alert" className="text-destructive text-xs">
                    {errors.first_name.message}
                  </p>
                ) : null}
              </div>

              <div className="space-y-1.5">
                <label htmlFor="last_name" className="block text-sm font-medium">
                  نام خانوادگی
                </label>
                <input
                  id="last_name"
                  type="text"
                  autoComplete="family-name"
                  aria-invalid={Boolean(errors.last_name)}
                  className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-sm outline-none focus-visible:ring-2"
                  {...register("last_name", {
                    required: "نام خانوادگی الزامی است.",
                  })}
                />
                {errors.last_name ? (
                  <p role="alert" className="text-destructive text-xs">
                    {errors.last_name.message}
                  </p>
                ) : null}
              </div>
            </div>

            <div className="space-y-1.5">
              <label htmlFor="email" className="block text-sm font-medium">
                ایمیل
              </label>
              <input
                id="email"
                type="email"
                dir="ltr"
                autoComplete="email"
                placeholder="name@example.com"
                aria-invalid={Boolean(errors.email)}
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("email", {
                  required: "ایمیل الزامی است.",
                })}
              />
              {errors.email ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.email.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-1.5">
              <label htmlFor="phone_number" className="block text-sm font-medium">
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
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("phone_number", {
                  required: "شماره موبایل الزامی است.",
                  pattern: {
                    value: /^[0-9]{11}$/,
                    message: "شماره موبایل باید دقیقاً ۱۱ رقم انگلیسی باشد.",
                  },
                })}
              />
              {errors.phone_number ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.phone_number.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-1.5">
              <label htmlFor="password" className="block text-sm font-medium">
                گذرواژه
              </label>
              <input
                id="password"
                type="password"
                dir="ltr"
                autoComplete="new-password"
                aria-invalid={Boolean(errors.password)}
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("password", {
                  required: "گذرواژه الزامی است.",
                  minLength: {
                    value: 8,
                    message: "گذرواژه باید حداقل ۸ کاراکتر باشد.",
                  },
                })}
              />
              {errors.password ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.password.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-1.5">
              <label htmlFor="password_confirmation" className="block text-sm font-medium">
                تکرار گذرواژه
              </label>
              <input
                id="password_confirmation"
                type="password"
                dir="ltr"
                autoComplete="new-password"
                aria-invalid={Boolean(errors.password_confirmation)}
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("password_confirmation", {
                  required: "تکرار گذرواژه الزامی است.",
                  validate: (value, formValues) =>
                    value === formValues.password || "تکرار گذرواژه با گذرواژه مطابقت ندارد.",
                })}
              />
              {errors.password_confirmation ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.password_confirmation.message}
                </p>
              ) : null}
            </div>

            <Button type="submit" className="w-full" disabled={isSubmitting}>
              {isSubmitting ? "در حال ثبت‌نام..." : "ثبت‌نام"}
            </Button>

            <p className="text-muted-foreground text-center text-sm">
              قبلاً ثبت‌نام کرده‌اید؟{" "}
              <Link to="/login" className="text-primary font-medium underline underline-offset-4">
                ورود به حساب کاربری
              </Link>
            </p>
          </form>
        </CardContent>
      </Card>
    </section>
  );
}
