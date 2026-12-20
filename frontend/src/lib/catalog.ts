import { requestJson } from "@/lib/http";
import type { SuccessEnvelope } from "@/mocks/contracts";
import {
  CATALOG_ENDPOINTS,
  type Category,
  type ProductCreatePayload,
  type ProductDetail,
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
