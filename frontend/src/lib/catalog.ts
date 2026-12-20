import { requestJson } from "@/lib/http";
import type { SuccessEnvelope } from "@/mocks/contracts";
import {
  CATALOG_ENDPOINTS,
  type Category,
  type PaginatedSuccessEnvelope,
  type ProductCreatePayload,
  type ProductDetail,
  type ProductUpdatePayload,
  type SellerProductItem,
} from "@/mocks/catalogContracts";

/**
 * دریافت فهرست دسته‌بندی‌های عمومی مرتب‌شده بر اساس نام (OP-CAT-01).
 */
export async function fetchCategories(): Promise<Category[]> {
  const response = await requestJson<SuccessEnvelope<Category[]>>(
    CATALOG_ENDPOINTS.OP_CAT_01.path,
    {
      method: CATALOG_ENDPOINTS.OP_CAT_01.method,
    },
  );
  return response.data;
}

/**
 * ثبت کالای جدید با ارسال multipart/form-data و هدر X-CSRFToken (OP-CAT-03).
 * فیلدهای seller و is_available هرگز از سمت کلاینت ارسال نمی‌شوند (BR-03).
 */
export async function createProduct(payload: ProductCreatePayload): Promise<ProductDetail> {
  const formData = new FormData();
  formData.append("title", payload.title.trim());
  formData.append("description", payload.description.trim());
  formData.append("price", String(payload.price));
  formData.append("sale_type", payload.sale_type);

  if (payload.category !== undefined && payload.category !== null) {
    formData.append("category", String(payload.category));
  }
  if (payload.image) {
    formData.append("image", payload.image);
  }

  const response = await requestJson<SuccessEnvelope<ProductDetail>>(
    CATALOG_ENDPOINTS.OP_CAT_03.path,
    {
      method: CATALOG_ENDPOINTS.OP_CAT_03.method,
      body: formData,
    },
  );
  return response.data;
}

/**
 * دریافت فهرست کالاهای مالک احراز هویت‌شده (OP-CAT-04).
 */
export async function fetchSellerProducts(
  page = 1,
  pageSize = 12,
): Promise<PaginatedSuccessEnvelope<SellerProductItem>> {
  const params = new URLSearchParams({
    page: String(page),
    page_size: String(pageSize),
  });
  return requestJson<PaginatedSuccessEnvelope<SellerProductItem>>(
    `${CATALOG_ENDPOINTS.OP_CAT_04.path}?${params.toString()}`,
    {
      method: CATALOG_ENDPOINTS.OP_CAT_04.method,
    },
  );
}

/**
 * دریافت جزئیات کالا و فلگ‌های قفل ویرایش (OP-CAT-05).
 */
export async function fetchProductDetail(productId: number): Promise<ProductDetail> {
  const path = CATALOG_ENDPOINTS.OP_CAT_05.path.replace("{product_id}", String(productId));
  const response = await requestJson<SuccessEnvelope<ProductDetail>>(path, {
    method: CATALOG_ENDPOINTS.OP_CAT_05.method,
  });
  return response.data;
}

/**
 * ویرایش کالا با رعایت قفل‌های سرور و پشتیبانی از تصویر یا حذف تصویر (OP-CAT-06).
 * فیلدهای seller و is_available هرگز از سمت کلاینت ارسال نمی‌شوند.
 */
export async function updateProduct(
  productId: number,
  payload: ProductUpdatePayload,
): Promise<ProductDetail> {
  const path = CATALOG_ENDPOINTS.OP_CAT_06.path.replace("{product_id}", String(productId));

  if (payload.image) {
    const formData = new FormData();
    if (payload.title !== undefined) {
      formData.append("title", payload.title.trim());
    }
    if (payload.description !== undefined) {
      formData.append("description", payload.description.trim());
    }
    if (payload.price !== undefined) {
      formData.append("price", String(payload.price));
    }
    if (payload.sale_type !== undefined) {
      formData.append("sale_type", payload.sale_type);
    }
    if (payload.category !== undefined) {
      formData.append("category", payload.category === null ? "" : String(payload.category));
    }
    formData.append("image", payload.image);

    const response = await requestJson<SuccessEnvelope<ProductDetail>>(path, {
      method: CATALOG_ENDPOINTS.OP_CAT_06.method,
      body: formData,
    });
    return response.data;
  }

  const jsonBody: Record<string, unknown> = {};
  if (payload.title !== undefined) {
    jsonBody.title = payload.title.trim();
  }
  if (payload.description !== undefined) {
    jsonBody.description = payload.description.trim();
  }
  if (payload.price !== undefined) {
    jsonBody.price = payload.price;
  }
  if (payload.sale_type !== undefined) {
    jsonBody.sale_type = payload.sale_type;
  }
  if (payload.category !== undefined) {
    jsonBody.category = payload.category;
  }
  if (payload.remove_image) {
    jsonBody.remove_image = true;
  }

  const response = await requestJson<SuccessEnvelope<ProductDetail>>(path, {
    method: CATALOG_ENDPOINTS.OP_CAT_06.method,
    body: JSON.stringify(jsonBody),
  });
  return response.data;
}
