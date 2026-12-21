import { expect, test } from "@playwright/test";

test("GATE-CAT: full Sprint 2 live catalog flow on desktop (1440px) and mobile (390px)", async ({
  page,
}) => {
  const pageErrors: Error[] = [];
  const consoleErrors: string[] = [];
  page.on("pageerror", (error) => {
    pageErrors.push(error);
  });
  page.on("console", (msg) => {
    if (msg.type() === "error") {
      consoleErrors.push(msg.text());
    }
  });

  await page.setViewportSize({ width: 1440, height: 900 });

  const uniqueSuffix = `${Date.now()}${Math.floor(Math.random() * 1000)}`.slice(-8);
  const email = `e2e.cat.${uniqueSuffix}@example.com`;
  const phone = `092${uniqueSuffix}`;
  const password = `GateCat!${uniqueSuffix}`;
  const initialTitle = `دوربین آنالوگ تست ${uniqueSuffix}`;
  const updatedTitle = `دوربین آنالوگ ویرایش‌شده ${uniqueSuffix}`;

  // 1. Guest access to protected catalog routes redirects to /login
  await page.goto("/products/new");
  await expect(page).toHaveURL(/\/login$/);
  await page.goto("/seller/products");
  await expect(page).toHaveURL(/\/login$/);

  // 2. Register and log in a fresh seller account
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
  await expect(page.getByRole("button", { name: "خروج" })).toBeVisible();

  // 3. Create a DIRECT product (CAT-P03 / OP-CAT-03)
  await page.goto("/products/new");
  await expect(page.getByRole("heading", { level: 1, name: "ثبت کالای جدید" })).toBeVisible();
  await page.getByLabel(/عنوان کالا/i).fill(initialTitle);
  await page.getByLabel(/توضیحات کالا/i).fill("توضیحات تست یکپارچه کاتالوگ روی PostgreSQL");
  await page.getByLabel(/قیمت فروش مستقیم/i).fill("4500000");
  await page.getByRole("button", { name: "ثبت و انتشار کالا" }).click();

  // 4. Verify redirect to CAT-P02 (/products/:id), owner state, and zero PII leak (DEC-26)
  await expect(page).toHaveURL(/\/products\/[1-9][0-9]*$/);
  const createdProductUrl = page.url();
  await expect(page.getByRole("heading", { level: 1, name: initialTitle })).toBeVisible();
  await expect(page.getByText("دید فروشنده مالک کالا")).toBeVisible();
  await expect(page.getByRole("main")).not.toContainText(email);
  await expect(page.getByRole("main")).not.toContainText(phone);

  // 5. My Products (CAT-P05 / OP-CAT-04) shows created product without delete button (DEC-06)
  await page.goto("/seller/products");
  await expect(page.getByRole("heading", { level: 1, name: "کالاهای من" })).toBeVisible();
  await expect(page.getByText(initialTitle)).toBeVisible();
  await expect(page.getByRole("button", { name: /حذف/i })).toHaveCount(0);

  // 6. Edit product (CAT-P04 / OP-CAT-06) and verify persistence
  await page.getByRole("link", { name: "ویرایش کالا" }).first().click();
  await expect(page).toHaveURL(/\/products\/[1-9][0-9]*\/edit$/);
  await page.getByLabel(/عنوان کالا/i).fill(updatedTitle);
  await page.getByLabel(/قیمت \(تومان\)/i).fill("4900000");
  await page.getByRole("button", { name: "ذخیره تغییرات" }).click();

  await expect(page).toHaveURL(/\/seller\/products$/);
  await expect(page.getByText(updatedTitle)).toBeVisible();

  // 7. Public catalog search (CAT-P01 / OP-CAT-02) synced with URL searchParams (AC-09)
  await page.goto("/products");
  await expect(page.getByRole("heading", { level: 1, name: "کاتالوگ کالاها" })).toBeVisible();
  await page.getByLabel("جستجو بر اساس عنوان کالا").fill(updatedTitle);
  await page.getByRole("button", { name: "جستجو" }).click();
  await expect(page).toHaveURL(/\?search=/);
  await expect(page.getByText(updatedTitle)).toBeVisible();
  await expect(page.getByRole("main")).not.toContainText(email);
  await expect(page.getByRole("main")).not.toContainText(phone);

  // 8. Empty state (CAT-P07) and filter reset
  await page.getByLabel("جستجو بر اساس عنوان کالا").fill(`no-such-item-${uniqueSuffix}`);
  await page.getByRole("button", { name: "جستجو" }).click();
  await expect(
    page.getByText("کالایی با عنوان یا دسته‌بندی انتخاب‌شده یافت نشد"),
  ).toBeVisible();
  await page.getByRole("button", { name: "پاک کردن فیلترها و نمایش همه کالاها" }).click();
  await expect(page).toHaveURL(/\/products$/);

  // 9. Mobile viewport (390px) check on catalog and product detail
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/products");
  await expect(page.getByRole("heading", { level: 1, name: "کاتالوگ کالاها" })).toBeVisible();
  await page.goto(createdProductUrl);
  await expect(page.getByRole("heading", { level: 1, name: updatedTitle })).toBeVisible();

  expect(pageErrors).toEqual([]);
  expect(consoleErrors).toEqual([]);
});
