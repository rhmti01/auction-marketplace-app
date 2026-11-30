import { useState } from "react";
import { RouterProvider } from "react-router";

import { createAppRouter } from "@/app/router";

export type AppProps = {
  router?: ReturnType<typeof createAppRouter>;
};

export function App({ router }: AppProps) {
  const [fallbackRouter] = useState<ReturnType<typeof createAppRouter> | null>(
    () => (router ? null : createAppRouter()),
  );
  const activeRouter = router ?? fallbackRouter;

  if (!activeRouter) {
    return null;
  }

  return <RouterProvider router={activeRouter} />;
}
