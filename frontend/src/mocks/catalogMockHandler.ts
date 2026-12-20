import {
  ALLOWED_IMAGE_MIME_TYPES,
  CATALOG_ENDPOINTS,
  DEFAULT_CATALOG_PAGE_SIZE,
  MAX_CATALOG_PAGE_SIZE,
  MAX_IMAGE_SIZE_BYTES,
  type Category,
  type PaginatedSuccessEnvelope,
  type ProductCard,
  type ProductDetail,
  type ProductEditLocks,
  type SaleType,
  type SellerProductItem,
} from "./catalogContracts";
import {
  MOCK_CATEGORIES,
  MOCK_PRODUCTS,
  MOCK_PUBLIC_SELLERS,
  type MockProductRecord,
} from "./catalogFixtures";
import type { ErrorEnvelope, FieldErrorItem, SuccessEnvelope } from "./contracts";
import {
  MOCK_CSRF_TOKEN,
  MOCK_ERROR_AUTH_REQUIRED,
  MOCK_ERROR_PERMISSION_DENIED,
} from "./fixtures";

export type CatalogMockState = {
  csrfToken: string;
  currentUserId: number | null;
  categories: Category[];
  products: MockProductRecord[];
  nextProductId: number;
};

function jsonResponse<T>(body: T, status: number): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

function successEnvelope<T>(data: T): SuccessEnvelope<T> {
  return { data, meta: null, error: null };
}

function fieldInvalidEnvelope(
  fieldErrors: Record<string, FieldErrorItem[]>,
  message = "لطفاً خطاهای مشخص‌شده در فرم را برطرف کنید.",
): ErrorEnvelope {
  return {
    data: null,
    error: { code: "FIELD_INVALID", message },
    field_errors: fieldErrors,
  };
}

function notFoundEnvelope(message = "کالای درخواستی یافت نشد."): ErrorEnvelope {
  return {
    data: null,
    error: { code: "RESOURCE_NOT_FOUND", message },
    field_errors: {},
  };
}

function getHeader(headers: HeadersInit | undefined, name: string): string | null {
  if (!headers) {
    return null;
  }
  return new Headers(headers).get(name);
}

function computeEditLocks(record: MockProductRecord): ProductEditLocks {
  const lockedByTradeOrStart = record.has_order || record.has_bids || record.auction_started;
  return {
    sale_type_locked: record.has_order || record.has_auction,
    price_locked: lockedByTradeOrStart,
    seller_locked: lockedByTradeOrStart,
    schedule_locked: lockedByTradeOrStart,
  };
}

function findCategory(state: CatalogMockState, categoryId: number | null): Category | null {
  if (categoryId === null) {
    return null;
  }
  return state.categories.find((c) => c.id === categoryId) ?? null;
}

function toProductCard(state: CatalogMockState, record: MockProductRecord): ProductCard {
  return {
    id: record.id,
    title: record.title,
    price: record.price,
    image_url: record.image_url,
    category: findCategory(state, record.category_id),
    sale_type: record.sale_type,
    is_available: record.is_available,
    created_at: record.created_at,
    auction_summary: null,
  };
}

function toSellerProductItem(state: CatalogMockState, record: MockProductRecord): SellerProductItem {
  return {
    id: record.id,
    title: record.title,
    price: record.price,
    image_url: record.image_url,
    category: findCategory(state, record.category_id),
    sale_type: record.sale_type,
    is_available: record.is_available,
    created_at: record.created_at,
    updated_at: record.updated_at,
    edit_locks: computeEditLocks(record),
  };
}

function toProductDetail(state: CatalogMockState, record: MockProductRecord): ProductDetail {
  const isOwner = state.currentUserId !== null && state.currentUserId === record.seller_id;
  const seller = MOCK_PUBLIC_SELLERS[record.seller_id] ?? {
    id: record.seller_id,
    first_name: "کاربر",
    last_name: "فروشنده",
  };
  return {
    id: record.id,
    title: record.title,
    description: record.description,
    price: record.price,
    image_url: record.image_url,
    category: findCategory(state, record.category_id),
    sale_type: record.sale_type,
    is_available: record.is_available,
    created_at: record.created_at,
    updated_at: record.updated_at,
    seller,
    capabilities: {
      is_owner: isOwner,
      can_edit: isOwner,
      can_direct_purchase: !isOwner && record.sale_type === "DIRECT" && record.is_available,
      can_bid: !isOwner && record.sale_type === "AUCTION" && record.is_available,
    },
    edit_locks: computeEditLocks(record),
    auction: null,
  };
}

function paginate<T>(items: T[], page: number, pageSize: number): PaginatedSuccessEnvelope<T> {
  const totalItems = items.length;
  const totalPages = totalItems === 0 ? 0 : Math.ceil(totalItems / pageSize);
  const start = (page - 1) * pageSize;
  return {
    data: items.slice(start, start + pageSize),
    meta: {
      page,
      page_size: pageSize,
      total_items: totalItems,
      total_pages: totalPages,
    },
    error: null,
  };
}

function parsePaginationParams(url: URL): { page: number; pageSize: number } | null {
  const rawPage = url.searchParams.get("page");
  const rawPageSize = url.searchParams.get("page_size");
  const page = rawPage === null ? 1 : Number(rawPage);
  const pageSize = rawPageSize === null ? DEFAULT_CATALOG_PAGE_SIZE : Number(rawPageSize);
  if (
    !Number.isInteger(page) ||
    page < 1 ||
    !Number.isInteger(pageSize) ||
    pageSize < 1 ||
    pageSize > MAX_CATALOG_PAGE_SIZE
  ) {
    return null;
  }
  return { page, pageSize };
}

type ParsedPayload = {
  values: Record<string, unknown>;
  imageFile: File | null;
};

function parseRequestPayload(init?: RequestInit): ParsedPayload | null {
  if (init?.body instanceof FormData) {
    const values: Record<string, unknown> = {};
    let imageFile: File | null = null;
    for (const [key, value] of init.body.entries()) {
      if (key === "image" && value instanceof File) {
        imageFile = value;
      } else {
        values[key] = value;
      }
    }
    return { values, imageFile };
  }
  if (typeof init?.body === "string") {
    try {
      const parsed = JSON.parse(init.body) as Record<string, unknown>;
      return { values: parsed, imageFile: null };
    } catch {
      return null;
    }
  }
  return null;
}

function validateImageFile(file: File | null): FieldErrorItem[] {
  if (!file) {
    return [];
  }
  const errors: FieldErrorItem[] = [];
  if (!ALLOWED_IMAGE_MIME_TYPES.includes(file.type as (typeof ALLOWED_IMAGE_MIME_TYPES)[number])) {
    errors.push({
      message: "فرمت تصویر باید JPEG، PNG یا WebP باشد.",
      code: "invalid_image_type",
    });
  }
  if (file.size > MAX_IMAGE_SIZE_BYTES) {
    errors.push({
      message: "حجم تصویر نباید بیشتر از ۵ مگابایت باشد.",
      code: "file_too_large",
    });
  }
  return errors;
}

function parsePositiveInteger(value: unknown): number | null {
  if (typeof value === "number") {
    return Number.isInteger(value) && value > 0 ? value : null;
  }
  if (typeof value === "string" && /^[1-9][0-9]*$/.test(value.trim())) {
    return Number(value.trim());
  }
  return null;
}

export function createInitialCatalogMockState(
  currentUserId: number | null = null,
): CatalogMockState {
  return {
    csrfToken: MOCK_CSRF_TOKEN,
    currentUserId,
    categories: MOCK_CATEGORIES.map((c) => ({ ...c })),
    products: MOCK_PRODUCTS.map((p) => ({ ...p })),
    nextProductId: 105,
  };
}

/**
 * هندلر ایزوله Mock برای توسعه موازی فرانت‌اند کاتالوگ مطابق OP-CAT-01..06.
 */
export function createCatalogMockFetch(initialState?: CatalogMockState) {
  const state = initialState ?? createInitialCatalogMockState();

  return async function catalogMockFetch(
    input: RequestInfo | URL,
    init?: RequestInit,
  ): Promise<Response> {
    const rawUrl =
      typeof input === "string"
        ? input
        : input instanceof URL
          ? input.toString()
          : input.url;
    const url = rawUrl.startsWith("http")
      ? new URL(rawUrl)
      : new URL(rawUrl, "http://127.0.0.1:5173");
    const pathname = url.pathname;
    const method = (init?.method ?? "GET").toUpperCase();

    // OP-CAT-01: GET /api/v1/categories/
    if (pathname === CATALOG_ENDPOINTS.OP_CAT_01.path && method === "GET") {
      const sorted = [...state.categories].sort((a, b) => a.name.localeCompare(b.name, "fa"));
      return jsonResponse(successEnvelope(sorted), 200);
    }

    // OP-CAT-02: GET /api/v1/products/
    if (pathname === CATALOG_ENDPOINTS.OP_CAT_02.path && method === "GET") {
      const paging = parsePaginationParams(url);
      if (!paging) {
        return jsonResponse(
          fieldInvalidEnvelope({ page: [{ message: "پارامتر صفحه‌بندی نامعتبر است.", code: "invalid" }] }),
          400,
        );
      }

      const search = (url.searchParams.get("search") ?? "").trim().toLowerCase();
      const categorySlug = (url.searchParams.get("category") ?? "").trim();

      const filtered = state.products
        .filter((p) => p.is_available) // DEC-05
        .filter((p) => (search ? p.title.toLowerCase().includes(search) : true))
        .filter((p) => {
          if (!categorySlug) {
            return true;
          }
          const cat = findCategory(state, p.category_id);
          return cat?.slug === categorySlug;
        })
        .sort((a, b) => b.created_at.localeCompare(a.created_at)) // DEC-27: -created_at
        .map((p) => toProductCard(state, p));

      return jsonResponse(paginate(filtered, paging.page, paging.pageSize), 200);
    }

    // OP-CAT-04: GET /api/v1/products/mine/
    if (pathname === CATALOG_ENDPOINTS.OP_CAT_04.path && method === "GET") {
      if (state.currentUserId === null) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }
      const paging = parsePaginationParams(url);
      if (!paging) {
        return jsonResponse(
          fieldInvalidEnvelope({ page: [{ message: "پارامتر صفحه‌بندی نامعتبر است.", code: "invalid" }] }),
          400,
        );
      }
      const mine = state.products
        .filter((p) => p.seller_id === state.currentUserId)
        .sort((a, b) => b.created_at.localeCompare(a.created_at))
        .map((p) => toSellerProductItem(state, p));

      return jsonResponse(paginate(mine, paging.page, paging.pageSize), 200);
    }

    // OP-CAT-03: POST /api/v1/products/
    if (pathname === CATALOG_ENDPOINTS.OP_CAT_03.path && method === "POST") {
      if (state.currentUserId === null) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }
      const csrfHeader = getHeader(init?.headers, "X-CSRFToken");
      if (!csrfHeader || csrfHeader !== state.csrfToken) {
        return jsonResponse(MOCK_ERROR_PERMISSION_DENIED, 403);
      }

      const parsed = parseRequestPayload(init);
      if (!parsed) {
        return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
      }

      const fieldErrors: Record<string, FieldErrorItem[]> = {};
      const title = typeof parsed.values.title === "string" ? parsed.values.title.trim() : "";
      const description =
        typeof parsed.values.description === "string" ? parsed.values.description.trim() : "";
      const price = parsePositiveInteger(parsed.values.price);
      const saleType =
        parsed.values.sale_type === "DIRECT" || parsed.values.sale_type === "AUCTION"
          ? (parsed.values.sale_type as SaleType)
          : null;

      if (!title || title.length > 200) {
        fieldErrors.title = [{ message: "عنوان کالا الزامی و حداکثر ۲۰۰ کاراکتر است.", code: "invalid" }];
      }
      if (!description) {
        fieldErrors.description = [{ message: "توضیحات کالا الزامی است.", code: "required" }];
      }
      if (price === null) {
        fieldErrors.price = [
          { message: "قیمت باید عدد صحیح مثبت (بدون اعشار) باشد.", code: "invalid" },
        ];
      }
      if (saleType === null) {
        fieldErrors.sale_type = [{ message: "نوع فروش نامعتبر است.", code: "invalid" }];
      } else if (saleType === "AUCTION") {
        // OQ-PM-01 / BR-22: Sprint 2 rejects orphan AUCTION products until Sprint 3 C1.
        fieldErrors.sale_type = [
          {
            message: "ثبت کالای مزایده‌ای تا فعال‌سازی ایجاد اتمیک مزایده در اسپرینت ۳ غیرفعال است.",
            code: "auction_deferred",
          },
        ];
      }

      let categoryId: number | null = null;
      if (parsed.values.category !== undefined && parsed.values.category !== null && parsed.values.category !== "") {
        const parsedCat = parsePositiveInteger(parsed.values.category);
        if (parsedCat === null || !state.categories.some((c) => c.id === parsedCat)) {
          fieldErrors.category = [{ message: "دسته‌بندی انتخاب‌شده معتبر نیست.", code: "invalid" }];
        } else {
          categoryId = parsedCat;
        }
      }

      const imageErrors = validateImageFile(parsed.imageFile);
      if (imageErrors.length > 0) {
        fieldErrors.image = imageErrors;
      }

      if (Object.keys(fieldErrors).length > 0) {
        return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
      }

      const nowIso = "2026-12-20T12:00:00+03:30";
      const created: MockProductRecord = {
        id: state.nextProductId++,
        seller_id: state.currentUserId, // BR-03: always server-derived
        title,
        description,
        price: price!,
        image_url: parsed.imageFile ? `/media/products/2026/12/${parsed.imageFile.name}` : null,
        category_id: categoryId,
        sale_type: "DIRECT",
        is_available: true,
        has_order: false,
        has_auction: false,
        has_bids: false,
        auction_started: false,
        created_at: nowIso,
        updated_at: nowIso,
      };
      state.products.push(created);

      return jsonResponse(successEnvelope(toProductDetail(state, created)), 201);
    }

    // OP-CAT-05 / OP-CAT-06: /api/v1/products/{product_id}/
    const detailMatch = pathname.match(/^\/api\/v1\/products\/([1-9][0-9]*)\/$/);
    if (detailMatch) {
      const productId = Number(detailMatch[1]);
      const record = state.products.find((p) => p.id === productId);

      if (method === "GET") {
        if (!record) {
          return jsonResponse(notFoundEnvelope(), 404);
        }
        return jsonResponse(successEnvelope(toProductDetail(state, record)), 200);
      }

      if (method === "PATCH") {
        if (state.currentUserId === null) {
          return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
        }
        const csrfHeader = getHeader(init?.headers, "X-CSRFToken");
        if (!csrfHeader || csrfHeader !== state.csrfToken) {
          return jsonResponse(MOCK_ERROR_PERMISSION_DENIED, 403);
        }
        if (!record) {
          return jsonResponse(notFoundEnvelope(), 404);
        }
        if (record.seller_id !== state.currentUserId) {
          return jsonResponse(
            {
              data: null,
              error: {
                code: "PERMISSION_DENIED",
                message: "شما اجازه ویرایش این کالا را ندارید.",
              },
              field_errors: {},
            } satisfies ErrorEnvelope,
            403,
          );
        }

        const parsed = parseRequestPayload(init);
        if (!parsed) {
          return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
        }

        const locks = computeEditLocks(record);
        const fieldErrors: Record<string, FieldErrorItem[]> = {};

        if (parsed.values.title !== undefined) {
          const title = typeof parsed.values.title === "string" ? parsed.values.title.trim() : "";
          if (!title || title.length > 200) {
            fieldErrors.title = [{ message: "عنوان کالا الزامی و حداکثر ۲۰۰ کاراکتر است.", code: "invalid" }];
          } else {
            record.title = title;
          }
        }

        if (parsed.values.description !== undefined) {
          const desc =
            typeof parsed.values.description === "string" ? parsed.values.description.trim() : "";
          if (!desc) {
            fieldErrors.description = [{ message: "توضیحات کالا الزامی است.", code: "required" }];
          } else {
            record.description = desc;
          }
        }

        if (parsed.values.sale_type !== undefined && parsed.values.sale_type !== record.sale_type) {
          if (locks.sale_type_locked) {
            fieldErrors.sale_type = [
              { message: "تا زمانی که مزایده یا سفارش وجود دارد، نوع فروش قابل تغییر نیست.", code: "locked" },
            ];
          } else if (parsed.values.sale_type === "AUCTION") {
            fieldErrors.sale_type = [
              { message: "تغییر نوع فروش به مزایده در اسپرینت ۳ فعال می‌شود.", code: "auction_deferred" },
            ];
          }
        }

        if (parsed.values.price !== undefined) {
          const nextPrice = parsePositiveInteger(parsed.values.price);
          if (nextPrice === null) {
            fieldErrors.price = [
              { message: "قیمت باید عدد صحیح مثبت (بدون اعشار) باشد.", code: "invalid" },
            ];
          } else if (nextPrice !== record.price && locks.price_locked) {
            fieldErrors.price = [
              { message: "پس از ثبت پیشنهاد یا سفارش یا شروع مزایده، قیمت قابل تغییر نیست.", code: "locked" },
            ];
          } else {
            record.price = nextPrice;
          }
        }

        if (parsed.values.category !== undefined) {
          if (parsed.values.category === null || parsed.values.category === "") {
            record.category_id = null;
          } else {
            const catId = parsePositiveInteger(parsed.values.category);
            if (catId === null || !state.categories.some((c) => c.id === catId)) {
              fieldErrors.category = [{ message: "دسته‌بندی انتخاب‌شده معتبر نیست.", code: "invalid" }];
            } else {
              record.category_id = catId;
            }
          }
        }

        const imageErrors = validateImageFile(parsed.imageFile);
        if (imageErrors.length > 0) {
          fieldErrors.image = imageErrors;
        } else if (parsed.imageFile) {
          record.image_url = `/media/products/2026/12/${parsed.imageFile.name}`;
        } else if (parsed.values.remove_image === true || parsed.values.remove_image === "true") {
          record.image_url = null;
        }

        if (Object.keys(fieldErrors).length > 0) {
          return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
        }

        record.updated_at = "2026-12-20T12:30:00+03:30";
        return jsonResponse(successEnvelope(toProductDetail(state, record)), 200);
      }

      // DEC-06: DELETE explicitly disallowed in Sprint 2
      if (method === "DELETE") {
        return jsonResponse(
          {
            data: null,
            error: {
              code: "PERMISSION_DENIED",
              message: "حذف کالا در اسپرینت ۲ مجاز نیست.",
            },
            field_errors: {},
          } satisfies ErrorEnvelope,
          403,
        );
      }
    }

    return jsonResponse(notFoundEnvelope("مسیر درخواستی یافت نشد."), 404);
  };
}
