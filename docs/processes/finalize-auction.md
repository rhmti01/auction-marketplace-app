# فرآیند پایان مزایده و تعیین برنده (Auction Finalization Workflow)

## ۱. هدف فرآیند (Objective)
ارزیابی پایان مهلت زمانی مزایده، تعیین برنده نهایی بر اساس بالاترین پیشنهاد معتبر، ثبت سفارش قطعی برای برنده، یا مختومه اعلام کردن مزایده در صورت عدم ثبت پیشنهاد.

## ۲. نقش‌های درگیر (Actors)
* **سیستم (System):** ارزیابی زمان پایان، جلوگیری از اجرای مکرر تسویه، انتخاب برنده و ثبت رکورد نهایی.
* **کاربر برنده (Winner):** کاربری که بالاترین پیشنهاد را ثبت کرده و سفارش به نام او ثبت می‌شود.
* **فروشنده (Seller):** کاربری که از نتیجه مزایده و وضعیت فروش کالای خود مطلع می‌شود.

## ۳. پیش‌شرط‌ها (Preconditions)
* کالا با روش فروش مزایده (`sale_type = AUCTION`) در سیستم تعریف شده باشد.
* رکورد مزایده متناظر در جدول `Auction` موجود باشد.

## ۴. مراحل اصلی فرآیند (Main Flow)
1. بررسی وضعیت مزایده در لحظه فراخوانی (هنگام درخواست مشاهده نتیجه یا سررسید زمان).
2. سیستم بررسی می‌کند که آیا مهلت مزایده سپری شده است (`now >= end_at`).
3. سیستم وضعیت تسویه قبلی را کنترل می‌کند (`finalized_at IS NULL`) تا از ثبت سفارش تکراری جلوگیری شود.
4. سیستم جدول `Bid` را بررسی می‌کند که آیا پیشنهادی برای این مزایده وجود دارد یا خیر.
5. در صورت وجود پیشنهاد:
   * رکوردی که بیشترین مبلغ را دارد (`highest_bid`) به عنوان پیشنهاد برنده انتخاب می‌شود.
   * خریدار متناظر با این پیشنهاد به عنوان برنده مزایده تعیین می‌گردد.
   * یک رکورد سفارش جدید در جدول `Order` با ارتباط به کالا، خریدار برنده و مبلغ پیشنهادی ایجاد می‌شود.
   * وضعیت کالا به «فروخته‌شده» تغییر می‌یابد.
   * فیلد `finalized_at` با زمان جاری تکمیل می‌شود.
6. وضعیت موفقیت‌آمیز تسویه و مشخصات برنده در پنل کاربری نمایش داده می‌شود.

## ۵. مسیرهای خطا و جایگزین (Alternative & Error Flows)
* **مزایده هنوز پایان نیافته است:** سیستم پیام «مزایده همچنان فعال است و امکان نهایی‌سازی وجود ندارد» بازمی‌گرداند.
* **مزایده قبلاً نهایی شده است (Idempotent Check):** سیستم فرآیند را مجدداً تکرار نمی‌کند و وضعیت نهایی ذخیره‌شده قبلی را نمایش می‌دهد.
* **مزایده بدون پیشنهاد خاتمه یافته است (No Bids):** سیستم فیلد `finalized_at` را ثبت کرده، هیچ رکوردی در جدول `Order` نمی‌سازد و وضعیت کالا را به عنوان «مزایده ناموفق/منقضی» علامت‌گذاری می‌کند تا فروشنده بتواند آن را تمدید یا تبدیل به فروش مستقیم کند.

## ۶. پس‌شرط‌ها (Postconditions)
* در صورت وجود پیشنهاد: رکورد جدید `Order` ثبت شده و کالا فروخته‌شده تلقی می‌شود.
* در هر دو حالت (با پیشنهاد یا بدون پیشنهاد): مزایده مختومه شده (`finalized_at` مقداردهی می‌شود) و امکان ثبت پیشنهاد جدید مسدود می‌گردد.

---

## ۷. نمودار فرآیند (Process Diagram)

```mermaid
flowchart TD
    subgraph System ["سیستم (System)"]
        CheckTime{"زمان پایان فرارسیده؟\n(now >= end_at)"}
        CheckFinalized{"قبلاً نهایی شده؟\n(finalized_at IS NOT NULL)"}
        CheckBids{"آیا پیشنهادی ثبت شده؟\n(bids.count > 0)"}
        SelectWinner["انتخاب رکورد با بیشترین مبلغ\n(highest_bid)"]
        CreateOrder["ایجاد رکورد Order\n(Product, Winner, Amount)"]
        MarkSold["تغییر وضعیت کالا به فروخته‌شده\n(is_available = False)"]
        SetFinalizedTime["ثبت زمان نهایی‌سازی\n(finalized_at = now)"]
        CloseNoWinner["علامت‌گذاری: مزایده بدون برنده\n(finalized_at = now)"]
        ReturnExistingState["بازگرداندن نتیجه ثبت‌شده قبلی"]
        ActiveError["نمایش خطا: مزایده هنوز فعال است"]
    end

    subgraph Participants ["کاربران ذی‌نفع (Winner & Seller)"]
        StartTrigger(["درخواست مشاهده نتیجه یا بررسی سیستمی"])
        ViewActiveNotice(["مشاهده زمان باقی‌مانده مزایده"])
        ViewNoWinnerResult(["اعلام پایان مزایده بدون برنده به فروشنده"])
        ViewWinnerResult(["نمایش فاکتور برنده به خریدار و اطلاع به فروشنده"])
    end

    StartTrigger --> CheckTime
    CheckTime -- "خیر" --> ActiveError
    ActiveError --> ViewActiveNotice

    CheckTime -- "بله" --> CheckFinalized
    CheckFinalized -- "بله" --> ReturnExistingState
    ReturnExistingState --> ViewWinnerResult

    CheckFinalized -- "خیر" --> CheckBids
    CheckBids -- "خیر" --> CloseNoWinner
    CloseNoWinner --> ViewNoWinnerResult

    CheckBids -- "بله" --> SelectWinner
    SelectWinner --> CreateOrder
    CreateOrder --> MarkSold
    MarkSold --> SetFinalizedTime
    SetFinalizedTime --> ViewWinnerResult