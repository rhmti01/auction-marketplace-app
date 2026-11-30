import { Link } from "react-router";

import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

/** Neutral catch-all fallback until product routes are approved under DEC-28. */
export function NotFoundShellPage() {
  return (
    <section aria-labelledby="not-found-heading">
      <Card className="max-w-lg">
        <CardHeader>
          <CardTitle>
            <h1 id="not-found-heading">Route Not Configured</h1>
          </CardTitle>
          <CardDescription>
            Application routes beyond the P2-04 foundation shell remain pending DEC-28 and P2-06
            contract approval.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <Button asChild variant="outline">
            <Link to="/">Return to Foundation Shell</Link>
          </Button>
        </CardContent>
      </Card>
    </section>
  );
}
