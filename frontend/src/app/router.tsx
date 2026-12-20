import { createBrowserRouter, type RouteObject } from "react-router";

import { GuestOnlyRoute, ProtectedRoute } from "@/components/auth/RouteGuards";
import { AppShell } from "@/components/layout/AppShell";
import { CreateProductPage } from "@/pages/CreateProductPage";
import { FoundationShellPage } from "@/pages/FoundationShellPage";
import { LoginPage } from "@/pages/LoginPage";
import { NotFoundShellPage } from "@/pages/NotFoundShellPage";
import { ProfilePage } from "@/pages/ProfilePage";
import { RegisterPage } from "@/pages/RegisterPage";

/**
 * پیکربندی مسیرهای برنامه منطبق با مسیرهای محصول در DEC-28 و حفاظت مسیرها.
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
        element: <GuestOnlyRoute />,
        children: [
          {
            path: "login",
            element: <LoginPage />,
          },
          {
            path: "register",
            element: <RegisterPage />,
          },
        ],
      },
      {
        element: <ProtectedRoute />,
        children: [
          {
            path: "profile",
            element: <ProfilePage />,
          },
          {
            path: "products/new",
            element: <CreateProductPage />,
          },
        ],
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
