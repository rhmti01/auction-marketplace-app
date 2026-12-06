import { useEffect, useState } from "react";
import { useForm } from "react-hook-form";

import { useAuth } from "@/app/auth-context";
import { PasswordChangeForm } from "@/components/profile/PasswordChangeForm";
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
  type ProfileUpdateRequest,
  type SafeUser,
  type SuccessEnvelope,
} from "@/mocks/contracts";

function isSafeUser(value: unknown): value is SafeUser {
  if (typeof value !== "object" || value === null) {
    return false;
  }
  const candidate = value as Partial<SafeUser>;
  return (
    typeof candidate.id === "number" &&
    typeof candidate.first_name === "string" &&
    typeof candidate.last_name === "string" &&
    typeof candidate.email === "string" &&
    typeof candidate.phone_number === "string"
  );
}

/**
 * صفحه پروفایل کاربری (ACC-P03 / ACC-P04 — /profile).
 * منطبق با OP-ACC-05، OP-ACC-06، DEC-03 و AC-05:
 * فقط فیلدهای مجاز نمایش داده می‌شوند؛ email و phone_number فقط‌خواندنی هستند
 * و username، is_staff و is_active هرگز نمایش یا ارسال نمی‌شوند.
 */
export function ProfilePage() {
  const { user, setAuthenticatedUser } = useAuth();
  const [profile, setProfile] = useState<SafeUser | null>(user);
  const [loadingProfile, setLoadingProfile] = useState(true);
  const [saveMessage, setSaveMessage] = useState<string | null>(null);
  const [serverError, setServerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    reset,
    setError,
    formState: { errors, isSubmitting },
  } = useForm<ProfileUpdateRequest>({
    defaultValues: {
      first_name: user?.first_name ?? "",
      last_name: user?.last_name ?? "",
    },
  });

  useEffect(() => {
    let active = true;
    async function loadProfile() {
      try {
        const response = await requestJson<SuccessEnvelope<SafeUser>>(
          ACCOUNTS_ENDPOINTS.OP_ACC_05.path,
        );
        if (!active) {
          return;
        }
        if (isSafeUser(response.data)) {
          setProfile(response.data);
          setAuthenticatedUser(response.data);
          reset({
            first_name: response.data.first_name,
            last_name: response.data.last_name,
          });
        }
      } catch (err) {
        if (!active) {
          return;
        }
        if (err instanceof HttpTransportError && err.status !== 401) {
          setServerError("دریافت اطلاعات پروفایل با خطا مواجه شد.");
        }
      } finally {
        if (active) {
          setLoadingProfile(false);
        }
      }
    }
    void loadProfile();
    return () => {
      active = false;
    };
  }, [reset, setAuthenticatedUser]);

  const onSubmit = async (values: ProfileUpdateRequest) => {
    setSaveMessage(null);
    setServerError(null);
    try {
      const response = await requestJson<SuccessEnvelope<SafeUser>>(
        ACCOUNTS_ENDPOINTS.OP_ACC_06.path,
        {
          method: ACCOUNTS_ENDPOINTS.OP_ACC_06.method,
          body: JSON.stringify({
            first_name: values.first_name.trim(),
            last_name: values.last_name.trim(),
          }),
        },
      );
      setProfile(response.data);
      setAuthenticatedUser(response.data);
      reset({
        first_name: response.data.first_name,
        last_name: response.data.last_name,
      });
      setSaveMessage("اطلاعات پروفایل با موفقیت به‌روزرسانی شد.");
    } catch (err) {
      if (err instanceof HttpTransportError) {
        const message = applyServerErrorEnvelope(err.body, setError);
        setServerError(message ?? "ذخیره تغییرات پروفایل انجام نشد.");
      } else {
        setServerError("خطا در برقراری ارتباط با سرور. لطفاً دوباره تلاش کنید.");
      }
    }
  };

  return (
    <section className="mx-auto w-full max-w-xl space-y-6 py-2" aria-labelledby="profile-heading">
      <Card>
        <CardHeader>
          <CardTitle>
            <h1 id="profile-heading" className="text-xl font-semibold tracking-tight">
              پروفایل کاربری
            </h1>
          </CardTitle>
          <CardDescription>
            مشاهده اطلاعات حساب و ویرایش نام و نام خانوادگی (ایمیل و شماره موبایل فقط‌خواندنی
            هستند).
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          {loadingProfile ? (
            <p className="text-muted-foreground text-sm">در حال بارگذاری اطلاعات پروفایل...</p>
          ) : null}

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            {saveMessage ? (
              <div
                role="status"
                className="border-primary/30 bg-primary/10 text-foreground rounded-md border px-3 py-2 text-sm"
              >
                {saveMessage}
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

            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-1.5">
                <label htmlFor="profile_first_name" className="block text-sm font-medium">
                  نام
                </label>
                <input
                  id="profile_first_name"
                  type="text"
                  autoComplete="given-name"
                  aria-invalid={Boolean(errors.first_name)}
                  className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-sm outline-none focus-visible:ring-2"
                  {...register("first_name", {
                    required: "نام الزامی است.",
                    validate: (value) => value.trim().length > 0 || "نام نمی‌تواند خالی باشد.",
                  })}
                />
                {errors.first_name ? (
                  <p role="alert" className="text-destructive text-xs">
                    {errors.first_name.message}
                  </p>
                ) : null}
              </div>

              <div className="space-y-1.5">
                <label htmlFor="profile_last_name" className="block text-sm font-medium">
                  نام خانوادگی
                </label>
                <input
                  id="profile_last_name"
                  type="text"
                  autoComplete="family-name"
                  aria-invalid={Boolean(errors.last_name)}
                  className="border-input bg-background focus-visible:ring-ring w-full rounded-md border px-3 py-2 text-sm outline-none focus-visible:ring-2"
                  {...register("last_name", {
                    required: "نام خانوادگی الزامی است.",
                    validate: (value) =>
                      value.trim().length > 0 || "نام خانوادگی نمی‌تواند خالی باشد.",
                  })}
                />
                {errors.last_name ? (
                  <p role="alert" className="text-destructive text-xs">
                    {errors.last_name.message}
                  </p>
                ) : null}
              </div>
            </div>

            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-1.5">
                <label htmlFor="profile_email" className="block text-sm font-medium">
                  ایمیل
                </label>
                <input
                  id="profile_email"
                  type="email"
                  dir="ltr"
                  readOnly
                  disabled
                  tabIndex={-1}
                  value={profile?.email ?? ""}
                  className="border-input bg-muted text-muted-foreground pointer-events-none w-full cursor-not-allowed select-none rounded-md border px-3 py-2 text-left text-sm"
                />
              </div>

              <div className="space-y-1.5">
                <label htmlFor="profile_phone_number" className="block text-sm font-medium">
                  شماره موبایل
                </label>
                <input
                  id="profile_phone_number"
                  type="tel"
                  dir="ltr"
                  readOnly
                  disabled
                  tabIndex={-1}
                  value={profile?.phone_number ?? ""}
                  className="border-input bg-muted text-muted-foreground pointer-events-none w-full cursor-not-allowed select-none rounded-md border px-3 py-2 text-left text-sm"
                />
              </div>
            </div>

            <Button type="submit" disabled={isSubmitting}>
              {isSubmitting ? "در حال ذخیره..." : "ذخیره تغییرات"}
            </Button>
          </form>
        </CardContent>
      </Card>

      <PasswordChangeForm />
    </section>
  );
}
