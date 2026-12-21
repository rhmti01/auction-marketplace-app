import type { ComponentProps } from "react";

import { cn } from "@/lib/utils";

/**
 * کامپوننت اختصاصی Textarea منطبق با دیزاین سیستم مزایده نگار (بدون دستگیره پیش‌فرض مرورگر).
 */
export function Textarea({ className, ...props }: ComponentProps<"textarea">) {
  return (
    <textarea
      data-slot="textarea"
      className={cn(
        "flex min-h-28 w-full resize-none rounded-xl border border-input bg-card px-3.5 py-2.5 text-sm leading-relaxed text-foreground shadow-xs transition-[color,box-shadow,border-color] outline-none",
        "placeholder:text-muted-foreground",
        "focus-visible:border-ring",
        "aria-invalid:border-destructive",
        "disabled:cursor-not-allowed disabled:bg-secondary disabled:text-muted-foreground disabled:opacity-80",
        className,
      )}
      {...props}
    />
  );
}
