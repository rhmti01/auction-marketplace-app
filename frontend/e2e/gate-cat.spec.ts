import { execFileSync } from "node:child_process";
import { randomInt } from "node:crypto";
import path from "node:path";

import { expect, test, type Page, type Response } from "@playwright/test";

const fixtureScript = `
import os
from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import connection
from apps.catalog.models import Category, Product

database = settings.DATABASES['default']
name = database['NAME']
host = database['HOST']
ci_database = os.environ.get('CI') == 'true' and name == 'auction_marketplace_ci'
local_database = os.environ.get('GATE_CAT_ALLOW_FIXTURES') == '1' and name.startswith('e2e_')
if database['ENGINE'] != 'django.db.backends.postgresql' or host not in ('127.0.0.1', 'localhost') or not (ci_database or local_database):
    raise RuntimeError('GATE-CAT requires an isolated local PostgreSQL database')
with connection.cursor() as cursor:
    cursor.execute('SHOW server_version_num')
    if int(cursor.fetchone()[0]) // 10000 != 17:
        raise RuntimeError('GATE-CAT requires PostgreSQL 17')
suffix = os.environ['GATE_CAT_SUFFIX']
seller = get_user_model().objects.create_user(email=f'gate-cat-seller-{suffix}@example.com', phone_number=f'093{suffix}', first_name='Gate', last_name='Seller', password=f'GateCat!{suffix}')
for index in (1, 2):
    category = Category.objects.create(name=f'Gate CAT {suffix} Category {index}', slug=f'gate-cat-{suffix}-{index}')
    Product.objects.create(seller=seller, category=category, title=f'Gate CAT {suffix} Product {index}', description='Synthetic acceptance fixture', price=1000000, sale_type=Product.SaleType.DIRECT)
`;

function seedCatalog(suffix: string) {
  const proxyTarget = process.env.VITE_DEV_PROXY_TARGET ?? "http://127.0.0.1:8000";
  if (!["http://127.0.0.1:8000", "http://localhost:8000"].includes(proxyTarget)) {
    throw new Error("GATE-CAT requires the local Django proxy target");
  }
  execFileSync(process.env.GATE_CAT_PYTHON ?? "python", ["manage.py", "shell", "-c", fixtureScript], {
    cwd: path.resolve(process.cwd(), "../backend"),
    env: { ...process.env, GATE_CAT_SUFFIX: suffix },
    stdio: "pipe",
  });
}

async function assertNoPrivateData(response: Response, email: string, phone: string) {
  const body = await response.text();
  expect(body).not.toContain(email);
  expect(body).not.toContain(phone);
  const parsed: unknown = JSON.parse(body);
  const inspect = (value: unknown): void => {
    if (Array.isArray(value)) {
      value.forEach(inspect);
    } else if (value && typeof value === "object") {
      for (const [key, nested] of Object.entries(value)) {
        expect(["email", "phone_number", "username", "password"]).not.toContain(key);
        inspect(nested);
      }
    }
  };
  inspect(parsed);
}

async function registerAndLogin(page: Page, email: string, phone: string, password: string) {
  await page.goto("/register");
  await page.getByLabel("نام", { exact: true }).fill("سارا");
  await page.getByLabel("نام خانوادگی").fill("احمدی");
  await page.getByLabel("ایمیل").fill(email);
  await page.getByLabel("شماره موبایل (۱۱ رقم)").fill(phone);
  await page.getByLabel("گذرواژه", { exact: true }).fill(password);
  await page.getByLabel("تکرار گذرواژه").fill(password);
  await page.getByRole("button", { name: "ثبت‌نام" }).click();
  await expect(page).toHaveURL(/\/login$/);
  await page.getByLabel("ایمیل یا شماره موبایل").fill(email);
  await page.getByLabel("گذرواژه").fill(password);
  await page.getByRole("button", { name: "ورود" }).click();
  await expect(page).toHaveURL(/\/$/);
}

for (const viewport of [{ name: "desktop", width: 1440, height: 900 }, { name: "mobile", width: 390, height: 844 }]) {
  test(`GATE-CAT live catalog flow on ${viewport.name}`, async ({ page }) => {
    test.setTimeout(90_000);
    await page.setViewportSize({ width: viewport.width, height: viewport.height });
    const suffix = String(randomInt(10_000_000, 100_000_000));
    const seedEmail = `gate-cat-seller-${suffix}@example.com`;
    const seedPhone = `093${suffix}`;
    const categoryName = `Gate CAT ${suffix} Category 1`;
    const categorySlug = `gate-cat-${suffix}-1`;
    const searchTerm = `Gate CAT ${suffix}`;
    const firstTitle = `${searchTerm} Product 1`;
    const secondTitle = `${searchTerm} Product 2`;
    const email = `gate-cat-buyer-${suffix}@example.com`;
    const phone = `092${suffix}`;
    const newTitle = `Created CAT ${suffix}`;
    const editedTitle = `Edited CAT ${suffix}`;
    const pageErrors: string[] = [];
    page.on("pageerror", (error) => pageErrors.push(error.message));
    page.on("console", (message) => {
      if (message.type() === "error") pageErrors.push(message.text());
    });
    seedCatalog(suffix);

    await page.goto("/products");
    await expect(page.getByRole("heading", { level: 1, name: "کاتالوگ کالاها" })).toBeVisible();
    await page.getByLabel("جستجو بر اساس عنوان کالا").fill(searchTerm);
    const listResponse = page.waitForResponse((response) => response.url().includes("/api/v1/products/?") && response.request().method() === "GET" && response.url().includes("category="));
    await page.getByRole("combobox", { name: "فیلتر دسته‌بندی" }).click();
    await page.getByRole("option", { name: categoryName, exact: true }).click();
    const filteredResponse = await listResponse;
    expect(filteredResponse.status()).toBe(200);
    await assertNoPrivateData(filteredResponse, seedEmail, seedPhone);
    await expect.poll(() => new URL(page.url()).searchParams.get("category")).toBe(categorySlug);
    await expect.poll(() => new URL(page.url()).searchParams.get("search")).toBe(searchTerm);
    await expect(page.getByText(firstTitle, { exact: true })).toBeVisible();
    await expect(page.getByText(secondTitle, { exact: true })).toHaveCount(0);
    await page.getByRole("link", { name: "مشاهده و ثبت سفارش" }).click();
    await expect(page.getByRole("heading", { level: 1, name: firstTitle })).toBeVisible();
    await expect(page.getByRole("main")).not.toContainText(seedEmail);
    await expect(page.getByRole("main")).not.toContainText(seedPhone);
    const detailResponse = await page.request.get(new URL(page.url()).pathname.replace("/products/", "/api/v1/products/"));
    expect(detailResponse.status()).toBe(200);
    const detailBody = await detailResponse.json();
    expect(Object.keys(detailBody.data.seller).sort()).toEqual(["first_name", "id", "last_name"]);
    expect(JSON.stringify(detailBody)).not.toContain(seedEmail);
    expect(JSON.stringify(detailBody)).not.toContain(seedPhone);

    await page.goto("/products/new");
    await expect(page).toHaveURL(/\/login$/);
    await page.goto("/seller/products");
    await expect(page).toHaveURL(/\/login$/);
    await registerAndLogin(page, email, phone, `GateCat!${suffix}`);
    await page.goto("/products/new");
    await page.getByLabel(/عنوان کالا/i).fill(newTitle);
    await page.getByLabel(/توضیحات کالا/i).fill("Synthetic live integration product");
    await page.getByLabel(/قیمت فروش مستقیم/i).fill("4500000");
    await page.getByRole("combobox", { name: /دسته‌بندی/i }).click();
    await page.getByRole("option", { name: categoryName, exact: true }).click();
    await page.getByRole("button", { name: "ثبت و انتشار کالا" }).click();
    await expect(page).toHaveURL(/\/products\/[1-9][0-9]*$/);
    const productUrl = page.url();
    await expect(page.getByRole("heading", { level: 1, name: newTitle })).toBeVisible();
    await page.goto("/seller/products");
    await expect(page.getByText(newTitle, { exact: true })).toBeVisible();
    await page.getByRole("link", { name: "ویرایش کالا" }).click();
    await page.getByLabel(/عنوان کالا/i).fill(editedTitle);
    await page.getByRole("button", { name: "ذخیره تغییرات" }).click();
    await expect(page).toHaveURL(/\/seller\/products$/);
    await expect(page.getByText(editedTitle, { exact: true })).toBeVisible();
    await page.goto(productUrl);
    await expect(page.getByRole("heading", { level: 1, name: editedTitle })).toBeVisible();
    await expect(page.getByRole("main")).not.toContainText(email);
    await expect(page.getByRole("main")).not.toContainText(phone);
    expect(pageErrors).toEqual([]);
  });
}
