import { Gavel, Tag } from "lucide-react";
import { Link } from "react-router";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { ProductCard as ProductCardDto } from "@/mocks/catalogContracts";

type ProductCardProps = {
  product: ProductCardDto;
};

function formatToman(amount: number): string {
  return `${amount.toLocaleString("fa-IR")} تومان`;
}

/**
 * کارت نمایش کالا در کاتالوگ عمومی (CAT-P01 — OP-CAT-02).
 * منطبق با فیگما 70:1130: فروش مستقیم (سبز) در برابر مزایده آنلاین (زرد).
 * بدون نمایش اطلاعات شخصی فروشنده (DEC-26).
 */
export function ProductCard({ product }: ProductCardProps) {
  const isAuction = product.sale_type === "AUCTION";

  return (
    <Card className="flex h-full flex-col justify-between overflow-hidden rounded-2xl border-[#E2E8F0] bg-white pt-0 pb-5
     shadow-[0_4px_16px_rgba(13,43,89,0.04)] transition-shadow hover:shadow-[0_10px_28px_rgba(13,43,89,0.08)]">
      <div>
        <div
          className={
            isAuction
              ? "aspect-[16/10] w-full overflow-hidden bg-[#FFFBEB]"
              : "aspect-[16/10] w-full overflow-hidden bg-[#F1F5F9]"
          }
        >
          {product.image_url ? (
            <img
              src={product.image_url}
              alt={product.title}
              className="h-full w-full object-cover"
              loading="lazy"
            />
          ) : (
            <div className="flex h-full w-full items-center justify-center">
              {isAuction ? (
                <Gavel className="size-8 text-[#D97706]" aria-hidden="true" />
              ) : (
                <Tag className="size-8 text-[#059669]" aria-hidden="true" />
              )}
            </div>
          )}
        </div>

        <CardHeader className="space-y-2.5 pt-5 pb-3">
          <div className="flex flex-wrap items-center justify-between gap-1.5">
            {isAuction ? (
              <Badge className="border-[#FDE68A] bg-[#FFFBEB] text-[#92400E]">
                مزایده آنلاین
              </Badge>
            ) : (
              <Badge className="border-[#A7F3D0] bg-[#ECFDF5] text-[#065F46]">
                فروش مستقیم
              </Badge>
            )}

            {product.category ? (
              <span className="truncate text-[11px] font-medium text-[#64748B]">
                {product.category.name}
              </span>
            ) : null}
          </div>

          <CardTitle className="line-clamp-2 min-h-[0.5rem] text-sm font-extrabold leading-relaxed text-[#0D2B59] sm:text-base">
            {product.title}
          </CardTitle>

          <div className="space-y-0.5 pt-1">
            <p className="text-[11px] font-medium text-[#64748B]">
              {isAuction ? "قیمت پایه" : "قیمت ثابت"}
            </p>
            <p
              className={
                isAuction
                  ? "text-sm font-extrabold text-[#B45309] sm:text-base"
                  : "text-sm font-extrabold text-[#059669] sm:text-base"
              }
            >
              {formatToman(product.price)}
            </p>
          </div>
        </CardHeader>
      </div>

      <CardContent className="pt-0">
        <Button
          asChild
          className={
            isAuction
              ? "h-10 w-full rounded-xl bg-[#F59E0B] text-xs font-bold text-[#0F172A] hover:bg-[#D97706] sm:text-sm"
              : "h-10 w-full rounded-xl bg-[#059669] text-xs font-bold text-white hover:bg-[#047857] sm:text-sm"
          }
        >
          <Link to={`/products/${product.id}`}>
            {isAuction ? "مشاهده و پیشنهاد مزایده" : "مشاهده و ثبت سفارش"}
          </Link>
        </Button>
      </CardContent>
    </Card>
  );
}
