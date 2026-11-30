import fs from "node:fs";
import { chromium, defineConfig, devices } from "@playwright/test";

function resolveChromiumChannel(): "chrome" | "msedge" | undefined {
  if (process.env.CI) {
    return undefined;
  }
  try {
    if (fs.existsSync(chromium.executablePath())) {
      return undefined;
    }
  } catch {
    // Fall through to system browser channels if Playwright cache is absent.
  }
  if (
    process.platform === "win32" &&
    fs.existsSync("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
  ) {
    return "chrome";
  }
  if (
    process.platform === "win32" &&
    fs.existsSync("C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe")
  ) {
    return "msedge";
  }
  return undefined;
}

export default defineConfig({
  testDir: "./e2e",
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: "list",
  use: {
    baseURL: "http://127.0.0.1:4173",
    trace: "on-first-retry",
  },
  projects: [
    {
      name: "chromium",
      use: {
        ...devices["Desktop Chrome"],
        channel: resolveChromiumChannel(),
      },
    },
  ],
  webServer: {
    command: "npm run build && npm run preview -- --host 127.0.0.1 --port 4173",
    url: "http://127.0.0.1:4173",
    reuseExistingServer: !process.env.CI,
    timeout: 60_000,
  },
});
