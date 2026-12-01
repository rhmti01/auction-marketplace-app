from django.core.management.base import BaseCommand

from apps.auctions.services import finalize_due_auctions


class Command(BaseCommand):
    help = "نهایی‌سازی مزایده‌های سررسیدشده و نهایی‌نشده"

    def handle(self, *args, **options):
        results = finalize_due_auctions()
        if not results:
            self.stdout.write("هیچ مزایده سررسیدشده‌ای برای نهایی‌سازی وجود ندارد.")
            return
        with_winner = sum(1 for _, order in results if order is not None)
        no_winner = len(results) - with_winner
        self.stdout.write(
            self.style.SUCCESS(
                f"{len(results)} مزایده نهایی شد ({with_winner} با برنده، {no_winner} بدون برنده)."
            )
        )
