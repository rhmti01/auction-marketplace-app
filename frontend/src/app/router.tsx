import { createBrowserRouter, type RouteObject } from "react-router";

import { AppShell } from "@/components/layout/AppShell";
import { FoundationShellPage } from "@/pages/FoundationShellPage";
import { NotFoundShellPage } from "@/pages/NotFoundShellPage";

/**
 * Route configuration initialized cleanly without finalized product routes
 * (product paths remain deferred until DEC-28 / P2-06).
 */
export const appRoutes: RouteObject[] = [
  {
    path: "/",
    element: <AppShell />,
    children: [
      {
        index: true,
        element: <FoundationShellPage />,
      },
      {
        path: "*",
        element: <NotFoundShellPage />,
      },
    ],
  },
];

export function createAppRouter() {
  return createBrowserRouter(appRoutes);
}
