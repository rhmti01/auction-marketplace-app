# فرآیند خرید مستقیم کالا (Direct Purchase Workflow)

## ۱. هدف فرآیند (Objective)
خرید فوری کالاهایی که با قیمت مقطوع عرضه شده‌اند، بررسی شرایط اعتبارسنجی تجاری، ایجاد سفارش قطعی و خارج کردن کالا از چرخه فروش مجدد.

## ۲. نقش‌های درگیر (Actors)
* **خریدار (Buyer):** کاربری که قصد خرید قطعی کالا را دارد.
* **سیستم (System):** وظیفه اعتبارسنجی وضعیت کاربر، بررسی کالا و ثبت سفارش در پایگاه داده را بر عهده دارد.

## ۳. پیش‌شرط‌ها (Preconditions)
* کالا با شناسه معتبر در سیستم ثبت شده باشد.
* نوع فروش کالا به صورت مستقیم (`sale_type = DIRECT`) باشد.

## ۴. مراحل اصلی فرآیند (Main Flow)
1. خریدار در صفحه جزئیات کالا، دکمه «خرید مستقیم» را کلیک می‌کند.
2. سیستم وضعیت احراز هویت خریدار را بررسی می‌کند.
3. سیستم بررسی می‌کند که آیا خریدار همان فروشنده کالا است یا خیر (`buyer != seller`).
4. سیستم وضعیت کالای موردنظر را بررسی می‌کند (آیا کالا از نوع فروش مستقیم است و قبلاً فروخته نشده؟).
5. سیستم سفارش جدیدی در وضعیت ثبت‌شده (`COMPLETED`) در اپلیکیشن `orders` ایجاد می‌کند.
6. سیستم وضعیت کالا را به عنوان «فروخته‌شده» علامت‌گذاری می‌کند تا امکان خرید مجدد سلب شود.
7. فاکتور سفارش به خریدار نمایش داده شده و فرآیند با موفقیت پایان می‌یابد.

## ۵. مسیرهای خطا و جایگزین (Alternative & Error Flows)
* **خطای عدم ورود (Not Authenticated):** کاربر به صفحه ورود هدایت شده و پس از ورود موفق به این مرحله برمی‌گردد.
* **خطای خرید کالای خود (Self-Purchase):** سیستم پیام خطا با عنوان «امکان خرید کالای متعلق به خودتان وجود ندارد» نمایش داده و عملیات لغو می‌شود.
* **خطای کالای نامعتبر یا مزایده‌ای (Invalid Sale Type):** سیستم پیام خطا با عنوان «این کالا تنها از طریق مزایده قابل خریداری است» صادر می‌کند.
* **خطای فروش قبلی (Already Sold / Out of Stock):** سیستم پیام خطا با عنوان «این کالا قبلاً فروخته شده است» صادر کرده و تراکنش لغو می‌شود.

## ۶. پس‌شرط‌ها (Postconditions)
* یک رکورد جدید در جدول `Order` با مشخصات خریدار، کالا و مبلغ قطعی ثبت می‌شود.
* دسترسی خرید مجدد این کالا مسدود می‌شود.

---

## ۷. نمودار فرآیند (Process Diagram)

```mermaid
flowchart TD
    subgraph Buyer ["خریدار (Buyer)"]
        Start(["شروع: کلیک روی دکمه خرید مستقیم"])
        RedirectLogin["ورود به حساب کاربری"]
        ViewErrorSelf["مشاهده خطای: خرید کالای خود مجاز نیست"]
        ViewErrorType["مشاهده خطای: کالا فروش مستقیم نیست"]
        ViewErrorSold["مشاهده خطای: کالا قبلاً فروخته شده"]
        SuccessOrder(["پایان: مشاهده فاکتور و تاییدیه سفارش"])
    end

    subgraph System ["سیستم (System)"]
        CheckAuth{"کاربر لاگین است؟"}
        CheckSeller{"خریدار مالک کالا است؟\n(buyer == seller)"}
        CheckSaleType{"نوع فروش مستقیم است؟\n(sale_type == DIRECT)"}
        CheckAvailability{"کالا فعال و موجود است؟\n(is_sold == False)"}
        CreateOrder["ایجاد رکورد Order\n(Buyer, Product, Amount)"]
        UpdateProduct["تغییر وضعیت کالا به فروخته‌شده\n(is_available = False)"]
    end

    Start --> CheckAuth
    CheckAuth -- "خیر" --> RedirectLogin
    RedirectLogin --> CheckAuth
    CheckAuth -- "بله" --> CheckSeller
    
    CheckSeller -- "بله" --> ViewErrorSelf
    CheckSeller -- "خیر" --> CheckSaleType
    
    CheckSaleType -- "خیر" --> ViewErrorType
    CheckSaleType -- "بله" --> CheckAvailability
    
    CheckAvailability -- "خیر" --> ViewErrorSold
    CheckAvailability -- "بله" --> CreateOrder
    
    CreateOrder --> UpdateProduct
    UpdateProduct --> SuccessOrder