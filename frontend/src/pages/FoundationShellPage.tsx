import { ShieldCheck } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

const FOUNDATION_MODULES = [
  "React + Vite + Strict TypeScript",
  "React Router v8 Shell Routing",
  "Tailwind CSS + shadcn/ui Base Config",
  "React Hook Form Integration Ready",
  "Native Fetch Transport Adapter Ready",
  "Vitest + RTL + Playwright Configured",
] as const;

/**
 * Initial root view confirming the SPA renders cleanly before feature routes,
 * API contracts (P2-06), or Figma design tokens (P2-07) are finalized.
 */
export function FoundationShellPage() {
  return (
    <section className="space-y-6" aria-labelledby="foundation-heading">
      <div className="space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="outline">ADR-001 Compliant</Badge>
          <Badge variant="outline">Zero Invented Endpoints</Badge>
        </div>
        <h1 id="foundation-heading" className="text-2xl font-semibold tracking-tight">
          Frontend Foundation Ready
        </h1>
        <p className="text-muted-foreground max-w-2xl text-sm">
          This minimal application shell verifies monorepo React rendering, routing, styling,
          type checking, and test harnesses ahead of Agent Kit milestones, API contract handoff,
          and Design System integration.
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-base">
            <ShieldCheck className="size-4" aria-hidden="true" />
            <span>Initialized Baseline Capabilities</span>
          </CardTitle>
          <CardDescription>
            Product routes, authentication flows, DTO schemas, and Figma theme tokens remain
            intentionally deferred to their authorized milestones.
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <ul className="grid gap-2 text-sm sm:grid-cols-2">
            {FOUNDATION_MODULES.map((item) => (
              <li key={item} className="bg-muted/50 rounded-md border px-3 py-2">
                {item}
              </li>
            ))}
          </ul>
          <div className="flex flex-wrap items-center gap-3 pt-1">
            <Button type="button" variant="secondary" disabled>
              Feature Routes Pending DEC-28 / P2-06
            </Button>
          </div>
        </CardContent>
      </Card>
    </section>
  );
}
