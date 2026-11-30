import type { FieldValues, Path, UseFormSetError } from "react-hook-form";

/**
 * Minimal React Hook Form integration helper for P2-04.
 *
 * Maps a generic field-to-message dictionary onto React Hook Form field state
 * without assuming any unapproved backend JSON error envelope format (DEC-31).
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
