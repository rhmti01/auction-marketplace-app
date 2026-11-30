import { Layers } from "lucide-react";
import { Link, Outlet } from "react-router";

import { Badge } from "@/components/ui/badge";

/**
 * Foundational application shell for P2-04.
 * Provides semantic landmarks without prematurely encoding product navigation links
 * (deferred until DEC-28 / P2-06 and Design System alignment in P2-07).
 */
export function AppShell() {
  return (
    <div className="bg-background text-foreground flex min-h-screen flex-col">
      <header className="border-b">
        <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4 sm:px-6">
          <Link
            to="/"
            className="inline-flex items-center gap-2 text-sm font-semibold tracking-tight"
          >
            <Layers className="size-4" aria-hidden="true" />
            <span>Auction Marketplace</span>
          </Link>
          <Badge variant="secondary">P2-04 Foundation Shell</Badge>
        </div>
      </header>

      <main className="mx-auto flex w-full max-w-5xl flex-1 flex-col px-4 py-8 sm:px-6">
        <Outlet />
      </main>

      <footer className="border-t">
        <div className="text-muted-foreground mx-auto flex max-w-5xl items-center justify-between px-4 py-4 text-xs sm:px-6">
          <span>ADR-001 Monorepo Frontend Baseline</span>
          <span>API contracts &amp; visual tokens pending P2-06 / P2-07</span>
        </div>
      </footer>
    </div>
  );
}
