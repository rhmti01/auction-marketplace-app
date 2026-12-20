import type {
  Category,
  ProductDetail,
  PublicSeller,
} from "./catalogContracts";

export const MOCK_PUBLIC_SELLERS: Record<number, PublicSeller> = {
  12: { id: 12, first_name: "سارا", last_name: "احمدی" },
  24: { id: 24, first_name: "علی", last_name: "کریمی" },
};

export const MOCK_CATEGORIES: Category[] = [
  { id: 1, name: "دوربین و عکاسی", slug: "cameras" },
  { id: 2, name: "کالای دیجیتال", slug: "digital-goods" },
  { id: 3, name: "کلکسیون و عتیقه", slug: "collectibles" },
  { id: 4, name: "لوازم خانگی", slug: "home-appliances" },
];

export type MockProductRecord = {
  id: number;
  seller_id: number;
  title: string;
  description: string;
  price: number;
  image_url: string | null;
  category_id: number | null;
  sale_type: "DIRECT" | "AUCTION";
  is_available: boolean;
  has_order: boolean;
  has_auction: boolean;
  has_bids: boolean;
  auction_started: boolean;
  created_at: string;
  updated_at: string;
};

export const MOCK_PRODUCTS: MockProductRecord[] = [
  {
    id: 101,
    seller_id: 12,
    title: "دوربین آنالوگ کانن AE-1 تمیز",
    description: "بسیار کم‌کارکرد به همراه لنز ۵۰ میلی‌متری و کیف چرمی اصلی.",
    price: 18500000,
    image_url: "/media/products/2026/12/canon-ae1.webp",
    category_id: 1,
    sale_type: "DIRECT",
    is_available: true,
    has_order: false,
    has_auction: false,
    has_bids: false,
    auction_started: false,
    created_at: "2026-12-19T10:00:00+03:30",
    updated_at: "2026-12-19T10:00:00+03:30",
  },
  {
    id: 102,
    seller_id: 24,
    title: "ساعت رومیزی برنجی قاجاری",
    description: "سالم و کلکسیونی، مناسب علاقه‌مندان به اشیای آنتیک.",
    price: 12000000,
    image_url: "/media/products/2026/12/antique-clock.jpg",
    category_id: 3,
    sale_type: "AUCTION",
    is_available: true,
    has_order: false,
    has_auction: true,
    has_bids: true,
    auction_started: true,
    created_at: "2026-12-18T15:30:00+03:30",
    updated_at: "2026-12-18T16:00:00+03:30",
  },
  {
    id: 103,
    seller_id: 12,
    title: "کیبورد مکانیکی بی‌سیم",
    description: "سوئیچ قهوه‌ای سایلنت، کارکرد ۲ ماهه با جعبه کامل.",
    price: 4200000,
    image_url: null,
    category_id: 2,
    sale_type: "DIRECT",
    is_available: false,
    has_order: false,
    has_auction: false,
    has_bids: false,
    auction_started: false,
    created_at: "2026-12-15T09:15:00+03:30",
    updated_at: "2026-12-17T11:20:00+03:30",
  },
  {
    id: 104,
    seller_id: 24,
    title: "لپ‌تاپ اولترابوک کارکرده",
    description: "رم ۱۶ گیگابایت، حافظه ۵۱۲ SSD، باتری سالم و بدون خط‌وخش.",
    price: 38000000,
    image_url: "/media/products/2026/12/ultrabook.png",
    category_id: 2,
    sale_type: "DIRECT",
    is_available: true,
    has_order: false,
    has_auction: false,
    has_bids: false,
    auction_started: false,
    created_at: "2026-12-20T08:00:00+03:30",
    updated_at: "2026-12-20T08:00:00+03:30",
  },
];

export const MOCK_PRODUCT_DETAIL_EXAMPLE: ProductDetail = {
  id: 101,
  title: "دوربین آنالوگ کانن AE-1 تمیز",
  description: "بسیار کم‌کارکرد به همراه لنز ۵۰ میلی‌متری و کیف چرمی اصلی.",
  price: 18500000,
  image_url: "/media/products/2026/12/canon-ae1.webp",
  category: MOCK_CATEGORIES[0] ?? null,
  sale_type: "DIRECT",
  is_available: true,
  created_at: "2026-12-19T10:00:00+03:30",
  updated_at: "2026-12-19T10:00:00+03:30",
  seller: { id: 12, first_name: "سارا", last_name: "احمدی" },
  capabilities: {
    is_owner: false,
    can_edit: false,
    can_direct_purchase: true,
    can_bid: false,
  },
  edit_locks: {
    sale_type_locked: false,
    price_locked: false,
    seller_locked: false,
    schedule_locked: false,
  },
  auction: null,
};
