/**
 * قراردادهای تایپ‌اسکریپت اسپرینت ۲ (کاتالوگ) مطابق docs/contracts/openapi.yaml (OP-CAT-01..06).
 * منبع حقیقت HTTP همچنان docs/contracts/openapi.yaml است.
 */

import type { ErrorEnvelope } from "./contracts";

export const CATALOG_ENDPOINTS = {
  OP_CAT_01: { method: "GET", path: "/api/v1/categories/" },
  OP_CAT_02: { method: "GET", path: "/api/v1/products/" },
  OP_CAT_03: { method: "POST", path: "/api/v1/products/" },
  OP_CAT_04: { method: "GET", path: "/api/v1/products/mine/" },
  OP_CAT_05: { method: "GET", path: "/api/v1/products/{product_id}/" },
  OP_CAT_06: { method: "PATCH", path: "/api/v1/products/{product_id}/" },
} as const;

export const ALLOWED_IMAGE_MIME_TYPES = [
  "image/jpeg",
  "image/png",
  "image/webp",
] as const;

export const MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024; // 5MB (DEC-13)
export const DEFAULT_CATALOG_PAGE_SIZE = 12; // DEC-27
export const MAX_CATALOG_PAGE_SIZE = 48;

export type SaleType = "DIRECT" | "AUCTION";

export type Category = {
  id: number;
  name: string;
  slug: string;
};

/** DTO امن نمایش فروشنده بدون email، phone_number یا username (DEC-26). */
export type PublicSeller = {
  id: number;
  first_name: string;
  last_name: string;
};

export type ProductCapabilities = {
  is_owner: boolean;
  can_edit: boolean;
  can_direct_purchase: boolean;
  can_bid: boolean;
};

export type ProductEditLocks = {
  sale_type_locked: boolean;
  price_locked: boolean;
  seller_locked: boolean;
  schedule_locked: boolean;
};

/** اسلات INT-04 برای اسپرینت ۳ (PB11)؛ در اسپرینت ۲ همواره null است. */
export type AuctionSummarySlot = Record<string, unknown> | null;

export type ProductCard = {
  id: number;
  title: string;
  price: number;
  image_url: string | null;
  category: Category | null;
  sale_type: SaleType;
  is_available: boolean;
  created_at: string;
  auction_summary: AuctionSummarySlot;
};

export type SellerProductItem = {
  id: number;
  title: string;
  price: number;
  image_url: string | null;
  category: Category | null;
  sale_type: SaleType;
  is_available: boolean;
  created_at: string;
  updated_at: string;
  edit_locks: ProductEditLocks;
};

export type ProductDetail = {
  id: number;
  title: string;
  description: string;
  price: number;
  image_url: string | null;
  category: Category | null;
  sale_type: SaleType;
  is_available: boolean;
  created_at: string;
  updated_at: string;
  seller: PublicSeller;
  capabilities: ProductCapabilities;
  edit_locks: ProductEditLocks;
  auction: AuctionSummarySlot;
};

export type ProductCreatePayload = {
  title: string;
  description: string;
  price: number;
  sale_type: SaleType;
  category?: number | null;
  image?: File | null;
};

export type ProductUpdatePayload = {
  title?: string;
  description?: string;
  price?: number;
  sale_type?: SaleType;
  category?: number | null;
  image?: File | null;
  remove_image?: boolean;
};

export type PaginationMeta = {
  page: number;
  page_size: number;
  total_items: number;
  total_pages: number;
};

export type PaginatedSuccessEnvelope<T> = {
  data: T[];
  meta: PaginationMeta;
  error: null;
};

export type CatalogApiErrorResponse = ErrorEnvelope;
