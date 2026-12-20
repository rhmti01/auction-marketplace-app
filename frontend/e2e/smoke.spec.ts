import { expect, test } from "@playwright/test";

test("application shell starts, renders, and handles unconfigured route fallback", async ({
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

  await page.goto("/");

  await expect(page).toHaveTitle(/مزایده نگار/);
  await expect(page.getByRole("banner")).toBeVisible();
  await expect(
    page.getByRole("heading", {
      level: 1,
      name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن",
    }),
  ).toBeVisible();

  await page.goto("/unknown-foundation-route");
  await expect(
    page.getByRole("heading", { level: 1, name: "صفحه مورد نظر یافت نشد" }),
  ).toBeVisible();
  await page.getByRole("link", { name: "بازگشت به صفحه اصلی" }).click();
  await expect(
    page.getByRole("heading", {
      level: 1,
      name: "خرید مستقیم یا رقابت در مزایده؛ شفاف، سریع و امن",
    }),
  ).toBeVisible();

  expect(pageErrors).toEqual([]);
  expect(consoleErrors).toEqual([]);
});
