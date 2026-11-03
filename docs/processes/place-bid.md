# فرآیند ثبت پیشنهاد قیمت در مزایده (Place a Bid Workflow)

## ۱. هدف فرآیند (Objective)
ارزیابی و ثبت یک پیشنهاد قیمت جدید روی کالای مزایده‌ای فعال، با رعایت شروط زمانی، بررسی عدم مالکیت پیشنهاددهنده و تضمین رقابتی بودن مبلغ پیشنهادی.

## ۲. نقش‌های درگیر (Actors)
* **پیشنهاددهنده (Bidder):** کاربری که قصد دارد روی کالا یک مبلغ جدید پیشنهاد دهد.
* **سیستم (System):** وظیفه اعتبارسنجی وضعیت مزایده، استخراج بالاترین پیشنهاد جاری و ثبت پیشنهاد معتبر در پایگاه داده را بر عهده دارد.

## ۳. پیش‌شرط‌ها (Preconditions)
* پیشنهاددهنده درخواست ثبت مبلغی برای یک مزایده را آغاز کرده باشد.
* درخواست شامل شناسه مزایده و مبلغ پیشنهادی باشد؛ وجود کالا و مزایده، روش فروش و وضعیت نهایی در خود فرآیند اعتبارسنجی می‌شوند.

## ۴. مراحل اصلی فرآیند (Main Flow)
1. پیشنهاددهنده مبلغ را وارد می‌کند و درخواست «ثبت پیشنهاد» می‌فرستد.
2. سیستم احراز هویت پیشنهاددهنده را بررسی می‌کند؛ پس از ورود موفق، فرآیند از همین نقطه ادامه می‌یابد.
3. سیستم وجود کالا و رکورد `Auction` متناظر را بررسی می‌کند.
4. سیستم بررسی می‌کند روش فروش کالا مزایده باشد (`sale_type = AUCTION`).
5. سیستم بررسی می‌کند مزایده قبلاً نهایی نشده باشد (`finalized_at IS NULL`).
6. سیستم بررسی می‌کند زمان شروع رسیده باشد (`now >= start_at`).
7. سیستم بررسی می‌کند مهلت ثبت پیشنهاد هنوز باز باشد (`now < end_at`). در لحظه `end_at` پیشنهاد جدید پذیرفته نمی‌شود تا با نهایی‌سازی هم‌زمان نشود.
8. سیستم بررسی می‌کند پیشنهاددهنده فروشنده کالا نباشد (`bidder != seller`).
9. سیستم بررسی می‌کند کالا در دسترس باشد (`Product.is_available = True`) و مبلغ، عددی مثبت و قابل ذخیره در `DecimalField(max_digits=12, decimal_places=2)` باشد.
10. سیستم مبلغ را با سابقه پیشنهادها مقایسه می‌کند:
   * **اگر پیشنهاد معتبری وجود نداشته باشد:** مبلغ باید دست‌کم برابر قیمت پایه کالا باشد (`amount >= Product.price`).
   * **اگر پیشنهاد قبلی وجود داشته باشد:** مبلغ باید از بیشترین مبلغ ثبت‌شده بیشتر باشد (`amount > highest_bid`).
11. در یک تراکنش، سیستم ردیف `Auction` را قفل می‌کند یا از سازوکار هم‌ارز پایگاه‌داده استفاده می‌کند؛ سپس دسترس‌بودن کالا، `finalized_at`، بازه زمانی و بیشترین پیشنهاد را دوباره بررسی می‌کند و فقط اگر مزایده هنوز باز و مبلغ معتبر باشد، رکورد `Bid` را ذخیره می‌کند. قفل مشترک با فرآیند نهایی‌سازی، از پذیرفتن پیشنهاد هم‌زمان با پایان مزایده یا پیشنهاد معتبرتر جلوگیری می‌کند.
12. سیستم نتیجه ثبت پیشنهاد را نمایش می‌دهد؛ بیشترین پیشنهاد از رکوردهای `Bid` به دست می‌آید و به‌روزرسانی جداگانه‌ای در `Auction` ذخیره نمی‌شود.

## ۵. مسیرهای خطا و جایگزین (Alternative & Error Flows)
* **عدم احراز هویت:** کاربر به صفحه ورود هدایت می‌شود؛ پس از ورود موفق درخواست دوباره اعتبارسنجی می‌شود. در صورت ورود ناموفق می‌تواند دوباره تلاش کند یا انصراف دهد؛ با انصراف پیشنهادی ثبت نمی‌شود.
* **خطای نبود کالا یا مزایده (Resource Not Found):** اگر کالا یا رکورد `Auction` موجود نباشد، پیشنهاد ثبت نمی‌شود.
* **خطای روش فروش نامعتبر:** اگر کالا برای فروش مستقیم عرضه شده باشد، ثبت پیشنهاد رد می‌شود.
* **خطای مزایده نهایی‌شده:** اگر `finalized_at` مقدار داشته باشد، پیشنهاد جدید پذیرفته نمی‌شود.
* **خطای قبل از شروع مزایده:** نمایش خطای «مزایده هنوز شروع نشده است».
* **خطای انقضای مزایده:** نمایش خطای «مهلت ثبت پیشنهاد در این مزایده به پایان رسیده است».
* **خطای پیشنهاد توسط مالک:** نمایش خطای «فروشنده نمی‌تواند روی کالای متعلق به خود پیشنهاد ثبت کند».
* **کالا در دسترس نیست:** اگر `is_available` برابر `False` باشد، پیشنهاد ثبت نمی‌شود.
* **مبلغ نامعتبر:** مقدار خالی، غیرعددی، غیرمتناهی، غیرمثبت، دارای بیش از دو رقم اعشار یا بیش از ۱۰ رقم در بخش صحیح پذیرفته نمی‌شود.
* **خطای مبلغ ناکافی (کمتر از پایه):** نمایش خطای «مبلغ پیشنهادی نمی‌تواند از قیمت پایه کمتر باشد».
* **خطای مبلغ ناکافی (کمتر از بالاترین پیشنهاد):** نمایش خطای «مبلغ پیشنهادی باید از بالاترین پیشنهاد فعلی بیشتر باشد».
* **خطای هم‌زمانی در ثبت پیشنهاد:** اگر مزایده تا زمان ثبت نهایی بسته شود یا پیشنهاد دیگری پذیرفته شود و مبلغ دیگر از بالاترین پیشنهاد بیشتر نباشد، رکورد ذخیره نمی‌شود و وضعیت فعلی به پیشنهاددهنده اعلام می‌شود.
* **خطای عمومی ثبت:** در صورت خطای دیگر هنگام ثبت، تراکنش بازگردانده می‌شود و پیام خطای عمومی نمایش داده می‌شود.

## ۶. پس‌شرط‌ها (Postconditions)
* فقط در صورت موفقیت اعتبارسنجی نهایی، یک رکورد `Bid` ذخیره می‌شود.
* پیشنهاددهنده تنها در صورتی بالاترین پیشنهاددهنده است که مبلغ رکورد او از همه پیشنهادهای ثبت‌شده بیشتر باشد؛ این مقدار از سابقه `Bid` محاسبه می‌شود.

---

## ۷. نمودار فرآیند (Process Diagram)

```mermaid
flowchart TD
    subgraph Bidder["پیشنهاددهنده"]
        Start(["شروع: ارسال مبلغ پیشنهادی"])
        Login["ورود به حساب یا انصراف"]
        ViewErrorNotFound["خطا: کالا یا مزایده پیدا نشد"]
        ViewErrorSaleType["خطا: کالا برای مزایده عرضه نشده است"]
        ViewErrorFinalized["خطا: مزایده قبلاً نهایی شده است"]
        ViewErrorNotStarted["خطا: مزایده هنوز شروع نشده"]
        ViewErrorEnded["خطا: مهلت مزایده پایان یافته"]
        ViewErrorOwner["خطا: ثبت پیشنهاد روی کالای خود مجاز نیست"]
        ViewErrorUnavailable["خطا: کالا در دسترس نیست"]
        ViewErrorInvalidAmount["خطا: مبلغ نامعتبر است"]
        ViewErrorLowAmount["خطا: مبلغ کمتر از حد مجاز است"]
        ViewErrorConcurrent["خطا: مزایده بسته شده یا مبلغ از بالاترین پیشنهاد فعلی بیشتر نیست"]
        ViewErrorGeneral["خطا: ثبت پیشنهاد ناموفق بود"]
        EndCancelled(["پایان: انصراف؛ بدون ثبت پیشنهاد"])
        EndError(["پایان: درخواست ناموفق؛ بدون ثبت پیشنهاد"])
        SuccessBid(["پایان: ثبت موفق پیشنهاد و به‌روزرسانی تاریخچه"])
    end

    subgraph System["سیستم"]
        CheckAuth{"کاربر وارد حساب شده است؟"}
        LoginResult{"نتیجه ورود؟"}
        CheckAuctionExists{"کالا و مزایده وجود دارند؟"}
        CheckSaleType{"روش فروش کالا مزایده است؟"}
        CheckFinalized{"مزایده قبلاً نهایی شده است؟"}
        CheckStarted{"زمان شروع مزایده رسیده است؟"}
        CheckWithinDeadline{"مهلت ثبت پیشنهاد پایان نیافته است؟"}
        CheckOwner{"پیشنهاددهنده فروشنده کالا است؟"}
        CheckAvailability{"کالا در دسترس است؟"}
        CheckAmount{"مبلغ مثبت و قابل ذخیره با حداکثر ۱۲ رقم و دو رقم اعشار است؟"}
        CheckPriorBids{"پیشنهاد پذیرفته‌شده قبلی وجود دارد؟"}
        CheckVsBase{"مبلغ دست‌کم برابر قیمت پایه است؟"}
        CheckVsHighest{"مبلغ از بالاترین پیشنهاد بیشتر است؟"}
        SaveBid["بررسی دوباره دسترسی کالا، وضعیت و زمان مزایده و بالاترین پیشنهاد؛ سپس ثبت پیشنهاد در یک عملیات یکپارچه"]
        CheckBidSaved{"پیشنهاد پس از بررسی نهایی پذیرفته شد؟"}
    end

    Start --> CheckAuth
    CheckAuth -- "خیر" --> Login
    Login --> LoginResult
    LoginResult -- "موفق" --> CheckAuth
    LoginResult -- "ناموفق؛ تلاش دوباره" --> Login
    LoginResult -- "انصراف" --> EndCancelled
    CheckAuth -- "بله" --> CheckAuctionExists

    CheckAuctionExists -- "خیر" --> ViewErrorNotFound
    CheckAuctionExists -- "بله" --> CheckSaleType

    CheckSaleType -- "خیر" --> ViewErrorSaleType
    CheckSaleType -- "بله" --> CheckFinalized

    CheckFinalized -- "بله" --> ViewErrorFinalized
    CheckFinalized -- "خیر" --> CheckStarted

    CheckStarted -- "خیر" --> ViewErrorNotStarted
    CheckStarted -- "بله" --> CheckWithinDeadline

    CheckWithinDeadline -- "خیر" --> ViewErrorEnded
    CheckWithinDeadline -- "بله" --> CheckOwner

    CheckOwner -- "بله" --> ViewErrorOwner
    CheckOwner -- "خیر" --> CheckAvailability
    CheckAvailability -- "خیر" --> ViewErrorUnavailable
    CheckAvailability -- "بله" --> CheckAmount
    CheckAmount -- "خیر" --> ViewErrorInvalidAmount
    CheckAmount -- "بله" --> CheckPriorBids

    CheckPriorBids -- "خیر" --> CheckVsBase
    CheckVsBase -- "خیر" --> ViewErrorLowAmount
    CheckVsBase -- "بله" --> SaveBid

    CheckPriorBids -- "بله" --> CheckVsHighest
    CheckVsHighest -- "خیر" --> ViewErrorLowAmount
    CheckVsHighest -- "بله" --> SaveBid

    SaveBid --> CheckBidSaved
    CheckBidSaved -- "بله" --> SuccessBid
    CheckBidSaved -- "خیر؛ دسترسی، زمان یا بالاترین پیشنهاد تغییر کرده" --> ViewErrorConcurrent
    CheckBidSaved -- "خیر؛ خطای دیگر" --> ViewErrorGeneral
    ViewErrorNotFound --> EndError
    ViewErrorSaleType --> EndError
    ViewErrorFinalized --> EndError
    ViewErrorNotStarted --> EndError
    ViewErrorEnded --> EndError
    ViewErrorOwner --> EndError
    ViewErrorUnavailable --> EndError
    ViewErrorInvalidAmount --> EndError
    ViewErrorLowAmount --> EndError
    ViewErrorConcurrent --> EndError
    ViewErrorGeneral --> EndError
```
