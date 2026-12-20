import { useState } from "react";
import { useForm } from "react-hook-form";
import { Link, useLocation, useNavigate } from "react-router";

import { useAuth } from "@/app/auth-context";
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
  type ErrorEnvelope,
  type LoginRequest,
  type SafeUser,
  type SuccessEnvelope,
} from "@/mocks/contracts";

type LoginLocationState = {
  from?: string;
  registered?: boolean;
} | null;

const NEUTRAL_AUTH_ERROR = "ایمیل/شماره موبایل یا گذرواژه نامعتبر است.";

/**
 * صفحه ورود کاربران (ACC-P02 — /login).
 * منطبق با OP-ACC-03، DEC-01، DEC-21، DEC-22 و AC-03/AC-04.
 */
export function LoginPage() {
  const { setAuthenticatedUser } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const locationState = (location.state as LoginLocationState) ?? null;

  const [authBannerError, setAuthBannerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    setError,
    formState: { errors, isSubmitting },
  } = useForm<LoginRequest>({
    defaultValues: {
      identifier: "",
      password: "",
    },
  });

  const onSubmit = async (values: LoginRequest) => {
    setAuthBannerError(null);
    try {
      const response = await requestJson<SuccessEnvelope<SafeUser>>(
        ACCOUNTS_ENDPOINTS.OP_ACC_03.path,
        {
          method: ACCOUNTS_ENDPOINTS.OP_ACC_03.method,
          body: JSON.stringify({
            identifier: values.identifier.trim(),
            password: values.password,
          }),
        },
      );

      setAuthenticatedUser(response.data);
      const targetPath =
        locationState?.from && locationState.from !== "/login" ? locationState.from : "/";
      void navigate(targetPath, { replace: true });
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const body = err.body as Partial<ErrorEnvelope> | null;
        if (err.status === 401 || body?.error?.code === "AUTH_INVALID") {
          setAuthBannerError(NEUTRAL_AUTH_ERROR);
          return;
        }
        const message = applyServerErrorEnvelope(err.body, setError);
        setAuthBannerError(message ?? "ورود انجام نشد. لطفاً اطلاعات را بررسی کنید.");
      } else {
        setAuthBannerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  return (
    <section className="mx-auto w-full max-w-md py-8 sm:py-12" aria-labelledby="login-heading">
      <Card className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white shadow-[0_12px_32px_rgba(13,43,89,0.06)]">
        <CardHeader className="space-y-3 pb-4 pt-7 text-center">
          <div className="mx-auto flex items-center justify-center gap-2.5">
            <BrandLogo size={36} />
            <span className="text-base font-extrabold text-[#0D2B59]">مزایده نگار</span>
          </div>
          <CardTitle>
            <h1 id="login-heading" className="text-2xl font-bold tracking-tight text-[#0D2B59]">
              ورود به حساب کاربری
            </h1>
          </CardTitle>
          <CardDescription className="text-sm leading-relaxed text-[#64748B]">
            با ایمیل یا شماره موبایل ۱۱ رقمی و گذرواژه خود وارد سامانه شوید.
          </CardDescription>
        </CardHeader>
        <CardContent className="px-6 pb-8 pt-2 sm:px-8">
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-5" noValidate>
            {locationState?.registered && !authBannerError ? (
              <div
                role="status"
                className="rounded-xl border border-[#A7F3D0] bg-[#ECFDF5] px-4 py-3 text-sm font-medium text-[#065F46]"
              >
                ثبت‌نام با موفقیت انجام شد. اکنون می‌توانید وارد حساب کاربری خود شوید.
              </div>
            ) : null}

            {authBannerError ? (
              <div
                role="alert"
                className="rounded-xl border border-[#FECACA] bg-[#FEF2F2] px-4 py-3 text-sm font-medium text-[#991B1B]"
              >
                {authBannerError}
              </div>
            ) : null}

            <div className="space-y-2">
              <label htmlFor="identifier" className="block text-sm font-semibold text-[#0D2B59]">
                ایمیل یا شماره موبایل
              </label>
              <input
                id="identifier"
                type="text"
                dir="ltr"
                autoComplete="username"
                aria-invalid={Boolean(errors.identifier)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("identifier", {
                  required: "ایمیل یا شماره موبایل الزامی است.",
                })}
              />
              {errors.identifier ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.identifier.message}
                </p>
              ) : null}
            </div>

            <div className="space-y-2">
              <label htmlFor="password" className="block text-sm font-semibold text-[#0D2B59]">
                گذرواژه
              </label>
              <input
                id="password"
                type="password"
                dir="ltr"
                autoComplete="current-password"
                aria-invalid={Boolean(errors.password)}
                className="h-11 w-full rounded-xl border border-[#CBD5E1] bg-[#F8FAFC] px-3.5 text-left text-sm text-[#0F172A] outline-none transition-colors focus-visible:border-[#0D47A1] focus-visible:bg-white focus-visible:ring-2 focus-visible:ring-[#0D47A1]/20"
                {...register("password", {
                  required: "گذرواژه الزامی است.",
                })}
              />
              {errors.password ? (
                <p role="alert" className="text-xs font-medium text-[#B91C1C]">
                  {errors.password.message}
                </p>
              ) : null}
            </div>

            <Button
              type="submit"
              className="h-11 w-full rounded-xl bg-[#0D47A1] text-sm font-bold text-white shadow-sm transition-colors hover:bg-[#0A3882]"
              disabled={isSubmitting}
            >
              {isSubmitting ? "در حال ورود..." : "ورود"}
            </Button>

            <p className="pt-1 text-center text-sm text-[#64748B]">
              حساب کاربری ندارید؟{" "}
              <Link
                to="/register"
                className="font-bold text-[#0D47A1] underline decoration-[#0D47A1]/40 underline-offset-4 transition-colors hover:text-[#0D2B59]"
              >
                ثبت‌نام
              </Link>
            </p>
          </form>
        </CardContent>
      </Card>
    </section>
  );
}
