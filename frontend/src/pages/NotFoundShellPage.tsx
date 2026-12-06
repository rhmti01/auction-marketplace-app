import { Link } from "react-router";

import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

/** صفحه پیش‌فرض برای مسیرهای نامعتبر یا پیکربندی‌نشده (DEC-28). */
export function NotFoundShellPage() {
  return (
    <section aria-labelledby="not-found-heading">
      <Card className="max-w-lg">
        <CardHeader>
          <CardTitle>
            <h1 id="not-found-heading">صفحه مورد نظر یافت نشد</h1>
          </CardTitle>
          <CardDescription>
            مسیر درخواستی در ساختار فعلی برنامه تعریف نشده یا هنوز پیاده‌سازی نشده است.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <Button asChild variant="outline">
            <Link to="/">بازگشت به صفحه اصلی</Link>
          </Button>
        </CardContent>
      </Card>
    </section>
  );
}
