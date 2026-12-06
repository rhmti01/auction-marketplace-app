import type { FieldValues, Path, UseFormSetError } from "react-hook-form";

import type { ErrorEnvelope } from "@/mocks/contracts";

/**
 * نگاشت دیکشنری خطاهای فیلدی به وضعیت فرم React Hook Form.
 */
export function applyFieldErrorMessages<TFieldValues extends FieldValues>(
  errors: Partial<Record<Path<TFieldValues>, string>>,
  setError: UseFormSetError<TFieldValues>,
): void {
  for (const fieldName of Object.keys(errors) as Path<TFieldValues>[]) {
    const message = errors[fieldName];
    if (typeof message === "string" && message.length > 0) {
      setError(fieldName, { type: "server", message });
    }
  }
}

function isErrorEnvelope(body: unknown): body is ErrorEnvelope {
  if (typeof body !== "object" || body === null) {
    return false;
  }
  const candidate = body as Partial<ErrorEnvelope>;
  return (
    candidate.data === null &&
    typeof candidate.error === "object" &&
    candidate.error !== null &&
    typeof candidate.error.message === "string" &&
    typeof candidate.field_errors === "object" &&
    candidate.field_errors !== null
  );
}

/**
 * نگاشت پاکت خطای استاندارد سرور (DEC-31) روی فیلدهای React Hook Form
 * و بازگرداندن پیام خطای کلی پاکت در صورت وجود.
 */
export function applyServerErrorEnvelope<TFieldValues extends FieldValues>(
  body: unknown,
  setError: UseFormSetError<TFieldValues>,
): string | null {
  if (!isErrorEnvelope(body)) {
    return null;
  }

  const mapped: Partial<Record<Path<TFieldValues>, string>> = {};
  for (const [field, items] of Object.entries(body.field_errors)) {
    const firstMessage = items[0]?.message;
    if (typeof firstMessage === "string" && firstMessage.length > 0) {
      mapped[field as Path<TFieldValues>] = firstMessage;
    }
  }
  applyFieldErrorMessages(mapped, setError);

  return body.error.message || null;
}
