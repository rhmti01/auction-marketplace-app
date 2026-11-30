import { render, screen } from "@testing-library/react";
import { createMemoryRouter, RouterProvider } from "react-router";
import { describe, expect, it } from "vitest";

import { App } from "@/app/App";
import { appRoutes } from "@/app/router";

describe("P2-04 Application Shell & Router", () => {
  it("renders the foundation shell on root path through App", () => {
    const router = createMemoryRouter(appRoutes, { initialEntries: ["/"] });
    render(<App router={router} />);

    expect(screen.getByRole("banner")).toBeInTheDocument();
    expect(screen.getByRole("main")).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { level: 1, name: /frontend foundation ready/i }),
    ).toBeInTheDocument();
    expect(screen.getByText(/p2-04 foundation shell/i)).toBeInTheDocument();
  });

  it("renders neutral fallback notice with accessible heading for unconfigured paths", () => {
    const router = createMemoryRouter(appRoutes, {
      initialEntries: ["/unconfigured-path"],
    });
    render(<RouterProvider router={router} />);

    expect(
      screen.getByRole("heading", { level: 1, name: /route not configured/i }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: /return to foundation shell/i }),
    ).toHaveAttribute("href", "/");
  });
});
