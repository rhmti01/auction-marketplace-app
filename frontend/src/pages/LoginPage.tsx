import { useState } from "react";
import { useForm } from "react-hook-form";
import { Link, useLocation, useNavigate } from "react-router";

import { useAuth } from "@/app/auth-context";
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
    <section className="mx-auto w-full max-w-md py-4" aria-labelledby="login-heading">
      <Card>
        <CardHeader>
          <CardTitle>
            <h1 id="login-heading" className="text-xl font-semibold tracking-tight">
              ورود به حساب کاربری
            </h1>
          </CardTitle>
          <CardDescription>
            با ایمیل یا شماره موبایل ۱۱ رقمی و گذرواژه خود وارد سامانه شوید.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            {locationState?.registered && !authBannerError ? (
              <div
                role="status"
                className="border-primary/30 bg-primary/10 text-foreground rounded-md border px-3 py-2 text-sm"
              >
                ثبت‌نام با موفقیت انجام شد. اکنون می‌توانید وارد حساب کاربری خود شوید.
              </div>
            ) : null}

            {authBannerError ? (
              <div
                role="alert"
                className="border-destructive/50 bg-destructive/10 text-destructive rounded-md border px-3 py-2 text-sm"
              >
                {authBannerError}
              </div>
            ) : null}

            <div className="space-y-1.5">
              <label htmlFor="identifier" className="block text-sm font-medium">
                ایمیل یا شماره موبایل
              </label>
              <input
                id="identifier"
                type="text"
                dir="ltr"
                autoComplete="username"
                aria-invalid={Boolean(errors.identifier)}
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("identifier", {
                  required: "ایمیل یا شماره موبایل الزامی است.",
                })}
              />
              {errors.identifier ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.identifier.message}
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
                autoComplete="current-password"
                aria-invalid={Boolean(errors.password)}
                className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-left text-sm outline-none focus-visible:ring-2"
                {...register("password", {
                  required: "گذرواژه الزامی است.",
                })}
              />
              {errors.password ? (
                <p role="alert" className="text-destructive text-xs">
                  {errors.password.message}
                </p>
              ) : null}
            </div>

            <Button type="submit" className="w-full" disabled={isSubmitting}>
              {isSubmitting ? "در حال ورود..." : "ورود"}
            </Button>

            <p className="text-muted-foreground text-center text-sm">
              حساب کاربری ندارید؟{" "}
              <Link to="/register" className="text-primary font-medium underline underline-offset-4">
                ثبت‌نام
              </Link>
            </p>
          </form>
        </CardContent>
      </Card>
    </section>
  );
}
