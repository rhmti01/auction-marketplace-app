import { type KeyboardEvent, useEffect, useId, useRef, useState } from "react";
import { Check, ChevronDown } from "lucide-react";

import { cn } from "@/lib/utils";

export type SelectOption = {
  value: string;
  label: string;
  disabled?: boolean;
};

type SelectProps = {
  id?: string;
  value: string;
  onValueChange: (value: string) => void;
  options: SelectOption[];
  placeholder?: string;
  disabled?: boolean;
  className?: string;
  "aria-label"?: string;
  "aria-invalid"?: boolean;
  "aria-describedby"?: string;
};

/**
 * کامپوننت اختصاصی Select منطبق با دیزاین سیستم مزایده نگار (بدون منوی پیش‌فرض مرورگر).
 * دارای پشتیبانی کامل از RTL، صفحه‌کلید، دسترس‌پذیری (combobox/listbox) و کلیک بیرون.
 */
export function Select({
  id,
  value,
  onValueChange,
  options,
  placeholder = "انتخاب کنید...",
  disabled = false,
  className,
  "aria-label": ariaLabel,
  "aria-invalid": ariaInvalid,
  "aria-describedby": ariaDescribedBy,
}: SelectProps) {
  const [open, setOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState(-1);
  const containerRef = useRef<HTMLDivElement>(null);
  const listboxId = useId();

  const selectedOption = options.find((opt) => opt.value === value) ?? null;

  useEffect(() => {
    if (!open) {
      return;
    }
    const handlePointerDown = (event: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(event.target as Node)) {
        setOpen(false);
      }
    };
    document.addEventListener("mousedown", handlePointerDown);
    return () => {
      document.removeEventListener("mousedown", handlePointerDown);
    };
  }, [open]);

  const handleToggle = () => {
    if (disabled) {
      return;
    }
    setOpen((prev) => {
      const next = !prev;
      if (next) {
        const selectedIdx = options.findIndex((opt) => opt.value === value);
        setActiveIndex(selectedIdx >= 0 ? selectedIdx : 0);
      }
      return next;
    });
  };

  const handleSelectOption = (option: SelectOption) => {
    if (option.disabled) {
      return;
    }
    onValueChange(option.value);
    setOpen(false);
  };

  const handleKeyDown = (event: KeyboardEvent<HTMLButtonElement>) => {
    if (disabled) {
      return;
    }
    if (event.key === "Escape") {
      setOpen(false);
      return;
    }
    if (event.key === "ArrowDown") {
      event.preventDefault();
      if (!open) {
        setOpen(true);
        const selectedIdx = options.findIndex((opt) => opt.value === value);
        setActiveIndex(selectedIdx >= 0 ? selectedIdx : 0);
      } else {
        setActiveIndex((prev) => Math.min(options.length - 1, prev + 1));
      }
      return;
    }
    if (event.key === "ArrowUp") {
      event.preventDefault();
      if (!open) {
        setOpen(true);
        const selectedIdx = options.findIndex((opt) => opt.value === value);
        setActiveIndex(selectedIdx >= 0 ? selectedIdx : options.length - 1);
      } else {
        setActiveIndex((prev) => Math.max(0, prev - 1));
      }
      return;
    }
    if ((event.key === "Enter" || event.key === " ") && open && activeIndex >= 0) {
      event.preventDefault();
      const target = options[activeIndex];
      if (target) {
        handleSelectOption(target);
      }
    }
  };

  return (
    <div ref={containerRef} data-slot="select-root" className={cn("relative w-full", className)}>
      <button
        id={id}
        type="button"
        role="combobox"
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={listboxId}
        aria-label={ariaLabel}
        aria-invalid={ariaInvalid}
        aria-describedby={ariaDescribedBy}
        disabled={disabled}
        data-slot="select-trigger"
        onClick={handleToggle}
        onKeyDown={handleKeyDown}
        className={cn(
          "flex h-11 w-full items-center justify-between gap-2 rounded-xl border border-input bg-card px-3.5 text-right text-sm text-foreground shadow-xs transition-[color,box-shadow,border-color] outline-none",
          "focus-visible:border-ring",
          "aria-invalid:border-destructive",
          "disabled:cursor-not-allowed disabled:bg-secondary disabled:text-muted-foreground disabled:opacity-80",
          open && "border-ring",
        )}
      >
        <span className={cn("truncate", !selectedOption && "text-muted-foreground")}>
          {selectedOption ? selectedOption.label : placeholder}
        </span>
        <ChevronDown
          aria-hidden="true"
          className={cn(
            "size-4 shrink-0 text-muted-foreground transition-transform duration-150",
            open && "rotate-180 text-ring",
          )}
        />
      </button>

      {open ? (
        <ul
          id={listboxId}
          role="listbox"
          data-slot="select-content"
          className="animate-popover-enter absolute space-y-1 right-0 left-0 z-50 mt-1.5 max-h-60 overflow-auto rounded-xl border border-border bg-card p-1.5 shadow-[0_12px_32px_rgba(13,43,89,0.12)]"
        >
          {options.map((option, index) => {
            const isSelected = option.value === value;
            const isActive = index === activeIndex;
            return (
              <li
                key={option.value}
                role="option"
                aria-selected={isSelected}
                aria-disabled={option.disabled}
                data-slot="select-item"
                onMouseEnter={() => setActiveIndex(index)}
                onClick={() => handleSelectOption(option)}
                className={cn(
                  "flex cursor-pointer items-center justify-between gap-2 rounded-lg px-3 py-2 text-sm transition-colors",
                  isSelected
                    ? "bg-[#E8EFFA] font-bold text-[#0D47A1]"
                    : isActive
                      ? "bg-accent text-accent-foreground"
                      : "text-foreground hover:bg-accent hover:text-accent-foreground",
                  option.disabled && "pointer-events-none opacity-50",
                )}
              >
                <span className="truncate">{option.label}</span>
                {isSelected ? (
                  <Check aria-hidden="true" className="size-4 shrink-0 text-[#0D47A1]" />
                ) : null}
              </li>
            );
          })}
        </ul>
      ) : null}
    </div>
  );
}
