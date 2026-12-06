import { expect, test } from "@playwright/test";

test("GATE-ACC: full Sprint 1 live integration flow via Vite proxy and PostgreSQL", async ({
  page,
}) => {
  const uniqueSuffix = `${Date.now()}${Math.floor(Math.random() * 1000)}`.slice(-8);
  const email = `e2e.user.${uniqueSuffix}@example.com`;
  const phone = `091${uniqueSuffix}`;
  const initialPassword = `GateAcc!${uniqueSuffix}`;
  const updatedPassword = `GateAccNew!${uniqueSuffix}`;

  // 1. Register a new user on /register (ACC-P01 / OP-ACC-02)
  await page.goto("/register");
  await expect(page.getByRole("heading", { level: 1, name: "ایجاد حساب کاربری" })).toBeVisible();

  await page.getByLabel("نام", { exact: true }).fill("سارا");
  await page.getByLabel("نام خانوادگی").fill("احمدی");
  await page.getByLabel("ایمیل").fill(email);
  await page.getByLabel("شماره موبایل (۱۱ رقم)").fill(phone);
  await page.getByLabel("گذرواژه", { exact: true }).fill(initialPassword);
  await page.getByLabel("تکرار گذرواژه").fill(initialPassword);
  await page.getByRole("button", { name: "ثبت‌نام" }).click();

  // DEC-02: Redirects to /login without auto-login
  await expect(page).toHaveURL(/\/login$/);
  await expect(page.getByRole("heading", { level: 1, name: "ورود به حساب کاربری" })).toBeVisible();

  // 2. Duplicate registration maps live server error onto the UI
  await page.goto("/register");
  await page.getByLabel("نام", { exact: true }).fill("سارا");
  await page.getByLabel("نام خانوادگی").fill("احمدی");
  await page.getByLabel("ایمیل").fill(email);
  await page.getByLabel("شماره موبایل (۱۱ رقم)").fill(phone);
  await page.getByLabel("گذرواژه", { exact: true }).fill(initialPassword);
  await page.getByLabel("تکرار گذرواژه").fill(initialPassword);
  await page.getByRole("button", { name: "ثبت‌نام" }).click();
  await expect(page.locator('[role="alert"]').first()).toBeVisible();
  await expect(page).toHaveURL(/\/register$/);

  // 3. Invalid login shows neutral AUTH_INVALID banner (ACC-P02 / OP-ACC-03)
  await page.goto("/login");
  await page.getByLabel("ایمیل یا شماره موبایل").fill(phone);
  await page.getByLabel("گذرواژه").fill("WrongPassword!99");
  await page.getByRole("button", { name: "ورود" }).click();
  await expect(page.getByRole("alert")).toContainText("ایمیل/شماره موبایل یا گذرواژه نامعتبر است.");

  // 4. Valid login with 11-digit phone number
  await page.getByLabel("گذرواژه").fill(initialPassword);
  await page.getByRole("button", { name: "ورود" }).click();
  await expect(page).toHaveURL(/\/$/);
  await expect(page.getByRole("button", { name: "خروج" })).toBeVisible();

  // 5. Visit /profile, reload browser, and verify real session persists (ACC-P03 / OP-ACC-05)
  await page.goto("/profile");
  await expect(page.getByRole("heading", { level: 1, name: "پروفایل کاربری" })).toBeVisible();
  await expect(page.getByLabel("ایمیل")).toHaveValue(email);
  await expect(page.getByLabel("شماره موبایل")).toHaveValue(phone);

  await page.reload();
  await expect(page.getByRole("heading", { level: 1, name: "پروفایل کاربری" })).toBeVisible();
  await expect(page.getByLabel("ایمیل")).toHaveValue(email);

  // 6. Update first_name & last_name (ACC-P04 / OP-ACC-06) and verify persistence after reload
  await page.getByLabel("نام", { exact: true }).fill("نگین");
  await page.getByLabel("نام خانوادگی").fill("کریمی");
  await page.getByRole("button", { name: "ذخیره تغییرات" }).click();
  await expect(page.getByRole("status")).toContainText("اطلاعات پروفایل با موفقیت به‌روزرسانی شد.");

  await page.reload();
  await expect(page.getByLabel("نام", { exact: true })).toHaveValue("نگین");
  await expect(page.getByLabel("نام خانوادگی")).toHaveValue("کریمی");

  // 7. Change password (OP-ACC-07)
  await page.getByLabel("گذرواژه فعلی").fill(initialPassword);
  await page.getByLabel("گذرواژه جدید", { exact: true }).fill(updatedPassword);
  await page.getByLabel("تکرار گذرواژه جدید").fill(updatedPassword);
  await page.getByRole("button", { name: "تغییر گذرواژه" }).click();
  await expect(page.getByText("گذرواژه با موفقیت تغییر یافت.")).toBeVisible();

  // 8. Logout (ACC-P05 / OP-ACC-04) invalidates session and protects /profile
  await page.getByRole("button", { name: "خروج" }).click();
  await expect(page).toHaveURL(/\/login$/);
  await expect(page.getByRole("button", { name: "خروج" })).toHaveCount(0);

  await page.goto("/profile");
  await expect(page).toHaveURL(/\/login$/);

  // 9. Login with the new password succeeds
  await page.getByLabel("ایمیل یا شماره موبایل").fill(email);
  await page.getByLabel("گذرواژه").fill(updatedPassword);
  await page.getByRole("button", { name: "ورود" }).click();
  await expect(page).toHaveURL(/\/$/);
  await expect(page.getByRole("button", { name: "خروج" })).toBeVisible();
});
