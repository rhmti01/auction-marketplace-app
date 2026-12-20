import { describe, expect, it } from "vitest";

import {
  CATALOG_ENDPOINTS,
  MAX_IMAGE_SIZE_BYTES,
  MOCK_CSRF_TOKEN,
  createCatalogMockFetch,
  createInitialCatalogMockState,
  type PaginatedSuccessEnvelope,
  type ProductCard,
  type ProductDetail,
  type SellerProductItem,
} from "@/mocks";

describe("Catalog API mock handler (OP-CAT-01..06)", () => {
  it("OP-CAT-01 returns sorted public categories without auth", async () => {
    const mockFetch = createCatalogMockFetch(createInitialCatalogMockState(null));
    const res = await mockFetch(CATALOG_ENDPOINTS.OP_CAT_01.path);
    expect(res.status).toBe(200);
    const json = await res.json();
    expect(json.meta).toBeNull();
    expect(json.error).toBeNull();
    expect(json.data.length).toBeGreaterThan(0);
    expect(json.data[0]).toHaveProperty("slug");
  });

  it("OP-CAT-02 hides unavailable items, filters by title + slug, and paginates", async () => {
    const mockFetch = createCatalogMockFetch(createInitialCatalogMockState(null));
    const res = await mockFetch(`${CATALOG_ENDPOINTS.OP_CAT_02.path}?search=کانن&category=cameras`);
    expect(res.status).toBe(200);
    const json = (await res.json()) as PaginatedSuccessEnvelope<ProductCard>;
    expect(json.data).toHaveLength(1);
    expect(json.data[0]?.title).toContain("کانن");
    expect(json.meta.page_size).toBe(12);
    expect(json.meta.total_items).toBe(1);

    const allRes = await mockFetch(CATALOG_ENDPOINTS.OP_CAT_02.path);
    const allJson = (await allRes.json()) as PaginatedSuccessEnvelope<ProductCard>;
    expect(allJson.data.every((p) => p.is_available)).toBe(true);
  });

  it("OP-CAT-03 creates DIRECT product with multipart image and rejects AUCTION / bad image", async () => {
    const mockFetch = createCatalogMockFetch(createInitialCatalogMockState(12));

    const validForm = new FormData();
    validForm.set("title", "ساعت هوشمند جدید");
    validForm.set("description", "آکبند با گارانتی");
    validForm.set("price", "9500000");
    validForm.set("sale_type", "DIRECT");
    validForm.set("category", "2");
    validForm.set("image", new File(["img"], "watch.webp", { type: "image/webp" }));

    const okRes = await mockFetch(CATALOG_ENDPOINTS.OP_CAT_03.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: validForm,
    });
    expect(okRes.status).toBe(201);
    const okJson = await okRes.json();
    expect(okJson.data.seller.id).toBe(12);
    expect(okJson.data.is_available).toBe(true);
    expect(okJson.data.auction).toBeNull();

    // OQ-PM-01: AUCTION creation rejected in Sprint 2
    const auctionRes = await mockFetch(CATALOG_ENDPOINTS.OP_CAT_03.path, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": MOCK_CSRF_TOKEN,
      },
      body: JSON.stringify({
        title: "کالای مزایده",
        description: "توضیح",
        price: 5000000,
        sale_type: "AUCTION",
      }),
    });
    expect(auctionRes.status).toBe(400);
    const auctionJson = await auctionRes.json();
    expect(auctionJson.error.code).toBe("FIELD_INVALID");
    expect(auctionJson.field_errors.sale_type).toBeDefined();

    // DEC-13: reject oversized image
    const bigFile = new File([new Uint8Array(MAX_IMAGE_SIZE_BYTES + 1)], "huge.jpg", {
      type: "image/jpeg",
    });
    const bigForm = new FormData();
    bigForm.set("title", "تصویر بزرگ");
    bigForm.set("description", "توضیح");
    bigForm.set("price", "100000");
    bigForm.set("sale_type", "DIRECT");
    bigForm.set("image", bigFile);

    const bigRes = await mockFetch(CATALOG_ENDPOINTS.OP_CAT_03.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: bigForm,
    });
    expect(bigRes.status).toBe(400);
    const bigJson = await bigRes.json();
    expect(bigJson.field_errors.image).toBeDefined();
  });

  it("OP-CAT-04 requires auth and returns only owner products with lock flags", async () => {
    const guestFetch = createCatalogMockFetch(createInitialCatalogMockState(null));
    expect((await guestFetch(CATALOG_ENDPOINTS.OP_CAT_04.path)).status).toBe(401);

    const ownerFetch = createCatalogMockFetch(createInitialCatalogMockState(12));
    const res = await ownerFetch(CATALOG_ENDPOINTS.OP_CAT_04.path);
    expect(res.status).toBe(200);
    const json = (await res.json()) as PaginatedSuccessEnvelope<SellerProductItem>;
    expect(json.data.length).toBe(2);
    expect(json.data[0]).toHaveProperty("edit_locks");
  });

  it("OP-CAT-05 exposes safe seller DTO without PII and returns 404 for missing product", async () => {
    const mockFetch = createCatalogMockFetch(createInitialCatalogMockState(null));
    const res = await mockFetch("/api/v1/products/101/");
    expect(res.status).toBe(200);
    const json = (await res.json()) as { data: ProductDetail };
    expect(json.data.seller).toEqual({ id: 12, first_name: "سارا", last_name: "احمدی" });
    expect("email" in json.data.seller).toBe(false);
    expect("phone_number" in json.data.seller).toBe(false);
    expect(json.data.auction).toBeNull();

    const missingRes = await mockFetch("/api/v1/products/99999/");
    expect(missingRes.status).toBe(404);
    const missingJson = await missingRes.json();
    expect(missingJson.error.code).toBe("RESOURCE_NOT_FOUND");
  });

  it("OP-CAT-06 enforces owner permission, edit locks (DEC-07/08), and forbids DELETE (DEC-06)", async () => {
    const otherUserFetch = createCatalogMockFetch(createInitialCatalogMockState(12));
    const forbiddenRes = await otherUserFetch("/api/v1/products/102/", {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": MOCK_CSRF_TOKEN,
      },
      body: JSON.stringify({ title: "تغییر غیرمجاز" }),
    });
    expect(forbiddenRes.status).toBe(403);

    const lockedOwnerFetch = createCatalogMockFetch(createInitialCatalogMockState(24));
    const lockedRes = await lockedOwnerFetch("/api/v1/products/102/", {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": MOCK_CSRF_TOKEN,
      },
      body: JSON.stringify({ price: 99000000, sale_type: "DIRECT" }),
    });
    expect(lockedRes.status).toBe(400);
    const lockedJson = await lockedRes.json();
    expect(lockedJson.field_errors.price).toBeDefined();
    expect(lockedJson.field_errors.sale_type).toBeDefined();

    const deleteRes = await lockedOwnerFetch("/api/v1/products/102/", {
      method: "DELETE",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
    });
    expect(deleteRes.status).toBe(403);
  });
});
