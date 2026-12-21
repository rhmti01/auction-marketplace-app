import { Card, CardContent, CardHeader } from "@/components/ui/card";

type CatalogSkeletonProps = {
  count?: number;
};

/**
 * اسکلت لودینگ کارت‌های کاتالوگ هنگام دریافت داده از سرور (OP-CAT-02).
 */
export function CatalogSkeleton({ count = 4 }: CatalogSkeletonProps) {
  return (
    <div
      role="status"
      aria-label="در حال بارگذاری کالاها"
      className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4"
    >
      {Array.from({ length: count }).map((_, index) => (
        <Card
          key={index}
          className="overflow-hidden rounded-2xl border-[#E2E8F0] bg-white pt-0 pb-5"
        >
          <div className="aspect-[16/10] w-full animate-pulse bg-[#E2E8F0]" />
          <CardHeader className="space-y-3 pt-5 pb-3">
            <div className="flex items-center justify-between gap-2">
              <div className="h-5 w-20 animate-pulse rounded-full bg-[#E2E8F0]" />
              <div className="h-4 w-16 animate-pulse rounded bg-[#F1F5F9]" />
            </div>
            <div className="h-5 w-4/5 animate-pulse rounded bg-[#E2E8F0]" />
            <div className="h-4 w-1/2 animate-pulse rounded bg-[#F1F5F9]" />
          </CardHeader>
          <CardContent className="pt-2">
            <div className="h-10 w-full animate-pulse rounded-xl bg-[#E2E8F0]" />
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
