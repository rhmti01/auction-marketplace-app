import { createBrowserRouter, type RouteObject } from "react-router";

import { GuestOnlyRoute, ProtectedRoute } from "@/components/auth/RouteGuards";
import { AppShell } from "@/components/layout/AppShell";
import { CatalogPage } from "@/pages/CatalogPage";
import { CreateProductPage } from "@/pages/CreateProductPage";
import { EditProductPage } from "@/pages/EditProductPage";
import { FoundationShellPage } from "@/pages/FoundationShellPage";
import { LoginPage } from "@/pages/LoginPage";
import { MyProductsPage } from "@/pages/MyProductsPage";
import { NotFoundShellPage } from "@/pages/NotFoundShellPage";
import { ProductDetailPage } from "@/pages/ProductDetailPage";
import { ProfilePage } from "@/pages/ProfilePage";
import { RegisterPage } from "@/pages/RegisterPage";

/**
 * پیکربندی مسیرهای برنامه منطبق با مسیرهای محصول در DEC-15 و DEC-28 و حفاظت مسیرها.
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
        path: "products",
        element: <CatalogPage />,
      },
      {
        path: "products/:id",
        element: <ProductDetailPage />,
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
          {
            path: "seller/products",
            element: <MyProductsPage />,
          },
          {
            path: "products/:id/edit",
            element: <EditProductPage />,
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
