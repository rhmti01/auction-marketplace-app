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

  await expect(page).toHaveTitle(/Auction Marketplace — Frontend Foundation/);
  await expect(page.getByRole("banner")).toBeVisible();
  await expect(
    page.getByRole("heading", { level: 1, name: "Frontend Foundation Ready" }),
  ).toBeVisible();

  await page.goto("/unknown-foundation-route");
  await expect(
    page.getByRole("heading", { level: 1, name: "Route Not Configured" }),
  ).toBeVisible();
  await page.getByRole("link", { name: "Return to Foundation Shell" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Frontend Foundation Ready" }),
  ).toBeVisible();

  expect(pageErrors).toEqual([]);
  expect(consoleErrors).toEqual([]);
});
