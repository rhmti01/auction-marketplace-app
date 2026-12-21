import { Search } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";

type EmptyCatalogStateProps = {
  hasFilters: boolean;
  onResetFilters: () => void;
};

/**
 * حالت خالی جستجو و فیلتر دسته‌بندی در کاتالوگ (CAT-P07).
 * منطبق با فیگما 70:1130.
 */
export function EmptyCatalogState({ hasFilters, onResetFilters }: EmptyCatalogStateProps) {
  return (
    <Card className="rounded-2xl border-[#E2E8F0] bg-white shadow-[0_4px_16px_rgba(13,43,89,0.04)]">
      <CardContent className="flex flex-col items-center justify-center gap-3 px-6 py-12 text-center">
        <div className="flex size-12 items-center justify-center rounded-full bg-[#E8EFFA] text-[#0D47A1]">
          <Search className="size-5" aria-hidden="true" />
        </div>

        <h2 className="text-base font-extrabold text-[#0D2B59] sm:text-lg">
          {hasFilters
            ? "کالایی با عنوان یا دسته‌بندی انتخاب‌شده یافت نشد"
            : "در حال حاضر کالای فعالی در کاتالوگ موجود نیست"}
        </h2>

        <p className="mx-auto max-w-md text-xs leading-relaxed text-[#64748B] sm:text-sm">
          {hasFilters
            ? "عبارت جستجو را ساده‌تر بنویسید یا فیلتر دسته‌بندی را به «همه دسته‌بندی‌ها» بازگردانید."
            : "کالاهای جدید پس از ثبت توسط فروشندگان در این بخش نمایش داده می‌شوند."}
        </p>

        {hasFilters ? (
          <Button
            type="button"
            onClick={onResetFilters}
            className="mt-2 h-10 rounded-xl bg-[#0D47A1] px-6 text-sm font-bold text-white hover:bg-[#0A3882]"
          >
            پاک کردن فیلترها و نمایش همه کالاها
          </Button>
        ) : null}
      </CardContent>
    </Card>
  );
}
