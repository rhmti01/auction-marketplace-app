# مستند طراحی پایگاه داده و دیاگرام ERD (Data Model Specification)

## ۱. معرفی معماری داده
این پایگاه داده بر اساس نیازهای سامانه فروش مستقیم و مزایده آنلاین کالا در قالب ۴ وب‌اپلیکیشن تفکیک‌شده طراحی شده است. روابط به‌گونه‌ای در نظر گرفته شده‌اند که ضمن حفظ یکپارچگی ارجاعی (Referential Integrity)، نیازمندی‌های فازهای آتی (مانند Managerها و بهینه‌سازی کوئری‌ها) را پوشش دهند.

---

## ۲. مشخصات تفصیلی مدل‌ها

### ۲.۱. اپلیکیشن `accounts`

#### مدل `User`
* **جدول دیتابیس:** `accounts_user`
* **توضیحات:** مبتنی بر `AbstractUser` جنگو به عنوان مدل اختصاصی کاربر. هر کاربر می‌تواند هم در نقش فروشنده و هم خریدار/پیشنهاددهنده فعالیت کند. *(در خط مبنای فاز اول `username` فعال بود؛ طبق مصوبه `MCR-001` استراتژی A در [MCR-001-user-identity.md](phase2/change-requests/MCR-001-user-identity.md)، `USERNAME_FIELD = "email"` است، `username` صرفاً داخلی و خودکار تولید می‌شود و هرگز در API/UI نمایش داده نمی‌شود، و `first_name`، `last_name`، `email` و `phone_number` ۱۱ رقمی `^[0-9]{11}$` در ثبت‌نام اجباری هستند.)*
* **فیلدهای کلیدی:**
  * `id` (BigAutoField, PK)
  * `username` (CharField, Unique — **داخلی و خودکار در `MCR-001` استراتژی A؛ غیرقابل‌نمایش در UI/API**)
  * `email` (EmailField, Unique, `USERNAME_FIELD` در `MCR-001`، نرمال‌سازی lowercase `DEC-21`)
  * `password` (CharField)
  * `first_name` (CharField — **اجباری و غیرخالی در `MCR-001`/`DEC-03`**)
  * `last_name` (CharField — **اجباری و غیرخالی در `MCR-001`/`DEC-03`**)
  * `is_active` (BooleanField, Default=True)
  * `date_joined` (DateTimeField, default=timezone.now)
  * `phone_number` (CharField, unique=True؛ **در `MCR-001`/`DEC-22` اجباری و ۱۱ رقم ASCII با الگوی `^[0-9]{11}$`؛ تحویل‌شده در Sprint 1 طی `PR #60` و `PR #62` با مهاجرت‌های روبه‌جلو `0003_alter_user_managers` و `0004_user_check_user_phone_number_format_and_more`**)

---

### ۲.۲. اپلیکیشن `catalog`

#### مدل `Category`
* **جدول دیتابیس:** `catalog_category`
* **توضیحات:** دسته‌بندی موضوعی کالاها برای تسهیل در جستجو و فیلتر کالا.
* **فیلدها:**
  * `id` (BigAutoField, PK)
  * `name` (CharField, max_length=100)
  * `slug` (SlugField, unique=True, max_length=120)

#### مدل `Product`
* **جدول دیتابیس:** `catalog_product`
* **توضیحات:** موجودیت کالا که می‌تواند فروش مستقیم یا مزایده‌ای باشد.
* **فیلدها:**
  * `id` (BigAutoField, PK)
  * `seller` (ForeignKey -> accounts.User, on_delete=PROTECT, related_name='products')
  * `category` (ForeignKey -> Category, on_delete=SET_NULL, null=True, related_name='products')
  * `title` (CharField, max_length=200)
  * `description` (TextField)
  * `price` (DecimalField, max_digits=12, decimal_places=2) — قیمت ثابت در خرید مستقیم یا قیمت پایه در مزایده
  * `image` (ImageField, upload_to='products/%Y/%m/', null=True, blank=True)
  * `sale_type` (CharField, choices=[('DIRECT', 'Direct Sale'), ('AUCTION', 'Auction')], default='DIRECT')
  * `is_available` (BooleanField, default=True) — آیا آگهی هنوز برای خرید یا مزایده در دسترس است؛ پس از ثبت خرید یا پایان مزایده `False` می‌شود.
  * `created_at` (DateTimeField, auto_now_add=True)
  * `updated_at` (DateTimeField, auto_now=True)
* **محدودیت‌ها (Constraints):**
  * `check_positive_price`: `price > 0`
  * `check_product_sale_type`: نوع فروش یکی از `DIRECT` یا `AUCTION` است.

---

### ۲.۳. اپلیکیشن `auctions`

#### مدل `Auction`
* **جدول دیتابیس:** `auctions_auction`
* **توضیحات:** نگهداری زمان‌بندی مزایده و زمان نهایی‌شدن نتیجه آن، برای کالاهای دارای نوع فروش مزایده.
* **فیلدها:**
  * `id` (BigAutoField, PK)
  * `product` (OneToOneField -> catalog.Product, on_delete=CASCADE, related_name='auction')
  * `start_at` (DateTimeField) — زمان آغاز مزایده
  * `end_at` (DateTimeField) — زمان پایان مهلت مزایده
  * `finalized_at` (DateTimeField, null=True, blank=True) — زمان نهایی‌شدن نتیجه مزایده، چه با برنده و چه بدون برنده
* **محدودیت‌ها (Constraints):**
  * `check_auction_dates`: `start_at < end_at`

#### مدل `Bid`
* **جدول دیتابیس:** `auctions_bid`
* **توضیحات:** تاریخچه پیشنهادهای قیمت ثبت‌شده توسط کاربران.
* **فیلدها:**
  * `id` (BigAutoField, PK)
  * `auction` (ForeignKey -> Auction, on_delete=PROTECT, related_name='bids')
  * `bidder` (ForeignKey -> accounts.User, on_delete=PROTECT, related_name='bids')
  * `amount` (DecimalField, max_digits=12, decimal_places=2) — مبلغ پیشنهادی
  * `created_at` (DateTimeField, auto_now_add=True)
* **محدودیت‌ها (Constraints):**
  * `check_positive_bid_amount`: `amount > 0`

---

### ۲.۴. اپلیکیشن `orders`

#### مدل `Order`
* **جدول دیتابیس:** `orders_order`
* **توضیحات:** رکورد نتیجه ثبت‌شده فروش که برای خرید مستقیم یا برنده مزایده ایجاد می‌شود. ثبت این رکورد پرداخت یا تحویل کالا را نشان نمی‌دهد.
* **فیلدها:**
  * `id` (BigAutoField, PK)
  * `product` (OneToOneField -> catalog.Product, on_delete=PROTECT, related_name='order')
  * `buyer` (ForeignKey -> accounts.User, on_delete=PROTECT, related_name='orders')
  * `amount` (DecimalField, max_digits=12, decimal_places=2) — مبلغ نهایی ثبت‌شده برای سفارش؛ مبلغ پرداخت‌شده نیست.
  * `winning_bid` (OneToOneField -> auctions.Bid, on_delete=PROTECT, null=True, blank=True)
  * `order_type` (CharField, choices=[('DIRECT', 'Direct Sale'), ('AUCTION', 'Auction Win')])
  * `status` (CharField, default='REGISTERED') — وضعیت ثبت سفارش؛ وضعیت پرداخت یا تحویل نیست.
  * `created_at` (DateTimeField, auto_now_add=True)

* **محدودیت‌ها (Constraints):** `amount > 0`، نوع سفارش یکی از `DIRECT` یا `AUCTION`، وضعیت `REGISTERED`، نبود پیشنهاد برنده در سفارش مستقیم، الزام آن برای سفارش مزایده‌ای، و یکتایی سفارش برای هر کالا و پیشنهاد برنده.

اعتبارسنجی مدل سفارش تطابق خریدار، کالا و مبلغ را نیز بررسی می‌کند. این بررسی فقط هنگام اجرای اعتبارسنجی مدل انجام می‌شود؛ ذخیره مستقیم ORM جایگزین سرویس تراکنشی فاز دوم نیست.

**محدوده مالی:** در مدل فعلی فیلد وضعیت پرداخت یا تحویل وجود ندارد. اتصال به درگاه، دریافت وجه، تسویه و پیگیری تحویل خارج از محدوده پروژه است.

---

## ۳. نمودار رابطه موجودیت‌ها (Entity Relationship Diagram - ERD)

```mermaid
erDiagram
    User ||--o{ Product : "sells"
    User ||--o{ Bid : "places"
    User ||--o{ Order : "buys"
    Category o|--o{ Product : "classifies"
    Product ||--o| Auction : "scheduled_in"
    Product ||--o| Order : "results_in"
    Auction ||--o{ Bid : "receives"
    Bid o|--o| Order : "wins"

    User {
        bigint id PK
        string username UK "internal-only (MCR-001)"
        string email UK "USERNAME_FIELD (MCR-001)"
        string first_name "required"
        string last_name "required"
        string phone_number UK "11 ASCII digits (DEC-22)"
        string password
        boolean is_active
        datetime date_joined
    }

    Category {
        bigint id PK
        string name
        string slug UK
    }

    Product {
        bigint id PK
        bigint seller_id FK
        bigint category_id FK
        string title
        text description
        decimal price
        string image
        string sale_type
        boolean is_available
        datetime created_at
        datetime updated_at
    }

    Auction {
        bigint id PK
        bigint product_id FK,UK
        datetime start_at
        datetime end_at
        datetime finalized_at
    }

    Bid {
        bigint id PK
        bigint auction_id FK
        bigint bidder_id FK
        decimal amount
        datetime created_at
    }

    Order {
        bigint id PK
        bigint product_id FK,UK
        bigint buyer_id FK
        bigint winning_bid_id FK,UK
        decimal amount
        string order_type
        string status
        datetime created_at
    }
```
