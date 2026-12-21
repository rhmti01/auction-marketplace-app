import type { ComponentProps } from "react";

import { cn } from "@/lib/utils";

/**
 * کامپوننت استاندارد Label منطبق با الگوی shadcn/ui.
 */
export function Label({ className, ...props }: ComponentProps<"label">) {
  return (
    <label
      data-slot="label"
      className={cn(
        "block text-sm font-bold leading-none text-navy select-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70",
        className,
      )}
      {...props}
    />
  );
}
