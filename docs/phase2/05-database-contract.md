# 05 — قرارداد پایگاه داده، مدل‌های موجود و گیت PostgreSQL

**وضعیت:** DRAFT | **معماری مرجع:** [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md) | **نوع:** قرارداد طراحی و بازبینی Baseline | **اجازه تغییر DB از طریق این سند:** ندارد.

## ۱. وضعیت مبنای بررسی‌شده

تنظیمات فعلی بک‌اند در `backend/config/settings.py` (منتقل‌شده از `config/settings.py` ریشه در خط مبنای تاریخی `71f4d3f` طی `P2-02` / `PR #2` به کمیت `46df0c6`) از PostgreSQL (`django.db.backends.postgresql`) استفاده می‌کند و مقادیر اتصال را از فایل `backend/.env` (مطابق `backend/.env.example`) از طریق `python-dotenv` می‌خواند. `backend/requirements.txt` شامل `Django==6.1.2`، `Pillow==13.0.0`، `psycopg[binary]==3.3.9` و `python-dotenv==1.2.4` است. `AUTH_USER_MODEL='accounts.User'`, `TIME_ZONE='Asia/Tehran'`, `USE_TZ=True`؛ در معماری مصوب مالک برای فاز دوم (`ADR-001`)، رابط کاربری انحصاری فروشگاه با **React (`frontend/`)** بر روی خروجی‌های `JsonResponse` و Django Forms ساخته می‌شود، در حالی که موتور داخلی `DjangoTemplates` برای **Django Admin** حفظ می‌گردد (تعارض درسی تحت `CON-05` همچنان باز است).

**نتیجه بررسی تاریخی SQLite (پیش از انتقال):** در بررسی فقط‌خواندنی اولیه، فایل محلی `db.sqlite3` شامل `User=1` (superuser فعال)، `Category=0`، `Product=0`، `Auction=0`، `Bid=0`، `Order=0` و همه ۳۴ رکورد migration بود. این فایل بدون انتقال داده کسب‌وکار نگه داشته شده بود و در جریان مهاجرت `P2-02` (`46df0c6`) پاک‌سازی شد.

**وضعیت تأییدشده PostgreSQL فعلی (انتقال `2026-11-24`، راستی‌آزمایی `2026-11-26`، تثبیت مستندات `71f4d3f`، مهاجرت به `backend/` در `P2-02` / `46df0c6`):** تنظیمات PostgreSQL در تاریخ `2026-11-24` (کمیت `648b864`) اعمال، در تاریخ `2026-11-26` روی مبنای کد، تست و وابستگی `8b1446a` تأیید و در کمیت `71f4d3f` مستندسازی نهایی فاز اول تثبیت شد (سپس هم‌ترازی اسناد فاز دوم در `P2-01` / `9df6432` و مهاجرت Monorepo به `backend/` در `P2-02` / `46df0c6` به `main` ادغام شدند). پایگاه داده `auction_marketplace_db` روی **PostgreSQL 17.12** با نقش `auction_marketplace_user` ایجاد و تمام ۳۴ migration موجود بدون حذف، بازنویسی یا squash روی آن اجرا شده‌اند: `accounts` از 0001 تا 0002، `catalog` از 0001 تا 0005، `auctions` از 0001 تا 0005، `orders` از 0001 تا 0004 به همراه اپ‌های داخلی `admin`، `auth`، `contenttypes` و `sessions` (`core` فایل migration ندارد). هر ۶ جدول اصلی دامنه، ۲۹ محدودیت (constraint) PostgreSQL و ۱ رکورد کاربر در `auction_marketplace_db` تأیید شده‌اند و همه ۴۷ تست پروژه روی پایگاه آزمون مجزای `test_auction_marketplace_db` موفق بوده‌اند. در خصوص پشتیبان‌گیری و بازیابی، در ممیزی `2026-11-26` به‌صورت مستقیم تأیید شد که پایگاه مجزای `auction_marketplace_restore_check` وجود دارد و شامل `34` رکورد `django_migrations`، `1` رکورد `accounts_user` و `29` محدودیت دامنه است؛ تهیه نسخه پشتیبان custom-format (حدود ۵۱ کیلوبایت)، بررسی `pg_restore --list` و اجرای `pg_restore` با کد خروج `0` بر اساس شواهد ارائه‌شده پیشین ثبت شده است.

> **قید حفظ‌شده مهاجرت Monorepo (`ADR-001` / `P2-02` `46df0c6`) و تطبیق پس از Sprint 1 (`MCR-001`):** در جابه‌جایی Django به `backend/`، تمام مدل‌ها، `app_label`ها (`core`، `accounts`، `catalog`، `auctions`، `orders`)، ۳۴ رکورد migration خط مبنای فاز اول، ۲۹ محدودیت PostgreSQL و ۴۷ تست پایه بدون تغییر حفظ شده‌اند. متعاقباً در Sprint 1، `MCR-001` بدون دستکاری `0001`/`0002` طی دو migration روبه‌جلو (`accounts/0003_alter_user_managers.py` در `PR #60` و `accounts/0004_user_check_user_phone_number_format_and_more.py` در `PR #62`) اجرا شد و مجموع فایل‌های migration کد مخزن را به **۳۶ مورد** (۱۸ دامنه + ۱۸ داخلی Django) و محدودیت‌های دامنه را به **۳۱ مورد** (+۲ قید روی `accounts_user`) رساند. در بررسی مستقیم `2026-12-17`، روی پایگاه آزمون `test_auction_marketplace_db` هر ۳۶ مهاجرت اعمال شده و `84` تست موفق بوده‌اند؛ اما در پایگاه توسعه محلی `auction_marketplace_db`، دستور `showmigrations` همچنان ۳۴ مهاجرت پایه را `[X]` و `accounts.0003`/`0004` را `[ ]` نشان می‌دهد (تا صدور مجوز مهاجرت محلی دست‌نخورده حفظ شده است).

## ۲. جدول مدل‌ها

| مدل/جدول | اپ | فیلدهای دامنه | رابطه‌ها و قیدهای مهم |
|---|---|---|---|
| `User`/`accounts_user` | accounts | فیلدهای AbstractUser + `email` + `phone_number` *(هدف و پیاده‌سازی `MCR-001` استراتژی A: `USERNAME_FIELD='email'`، `username` داخلی، `first_name`/`last_name`/`phone_number` ۱۱ رقمی اجباری)* | email یکتا و lowercase؛ در خط مبنای فاز ۱ phone اختیاری و در `MCR-001` طی `PR #60`/`#62` با مهاجرت‌های روبه‌جلو `0003` و `0004` و قیدهای DB (`check_user_phone_number_format`، `check_user_email_normalized`) اعمال شده است |
| `Category`/`catalog_category` | catalog | `name≤100`, `slug≤120` | slug یکتا/Unicode |
| `Product`/`catalog_product` | catalog | seller,category,title≤200,description,price,image,sale_type,is_available,created_at,updated_at | seller PROTECT, category SET_NULL, price>0, sale_type DIRECT/AUCTION |
| `Auction`/`auctions_auction` | auctions | product,start_at,end_at,finalized_at? | Product OneToOne/CASCADE, `start_at<end_at` |
| `Bid`/`auctions_bid` | auctions | auction,bidder,amount,created_at | هر دو FK PROTECT، amount>0 |
| `Order`/`orders_order` | orders | buyer,product,order_type,status,amount,winning_bid?,created_at | Product OneToOne/PROTECT، Bid OneToOne/PROTECT، buyer PROTECT، amount>0، DIRECT بدون Bid / AUCTION با Bid، status REGISTERED |

`TimeStampedModel` در core انتزاعی است، جدول جداگانه ندارد؛ صرفاً `Product` از آن ارث می‌برد. مدل‌های دیگر ممکن است فقط `created_at` یا زمان‌های اختصاصی داشته باشند.

## ۳. فیلدهای دقیق و دامنه‌ها

### accounts.User

**خط مبنای تاریخی فاز اول (`71f4d3f` / `4a5d399`):** `username`، `email: EmailField(unique=True)`، `password` هش‌شده، `first_name`, `last_name`, `is_active`, `is_staff`, `is_superuser`, `date_joined` و `phone_number: CharField(max_length=15,blank=True,null=True,unique=True)`.

**طراحی مصوب و وضعیت کد جاری (`MCR-001` استراتژی A در [MCR-001-user-identity.md](change-requests/MCR-001-user-identity.md)):** حفظ `AbstractUser`، تنظیم `USERNAME_FIELD = "email"`، تولید خودکار `username` داخلی در `CustomUserManager` (ممنوعیت افشا در API/UI/فرم)، اجباری و غیرخالی بودن `first_name` و `last_name` (`DEC-03`)، نرمال‌سازی lowercase ایمیل (`DEC-21`)، اجباری و یکتا بودن `phone_number` با الگوی ۱۱ رقم ASCII `^[0-9]{11}$` (`DEC-22`)، و احراز هویت با `EmailOrPhoneBackend` (`DEC-01`). در طراحی Stage 2 یک مهاجرت پیش‌رو `0003` پیش‌بینی شده بود، ولی در اجرای عملی Sprint 1 بدون دستکاری `0001`/`0002` طی دو مهاجرت روبه‌جلو پیاده شد: `0003_alter_user_managers.py` (`PR #60`) و `0004_user_check_user_phone_number_format_and_more.py` (`PR #62` شامل قیدهای `check_user_phone_number_format` با حفظ ایمن ردیف‌های `NULL` پیشین و `check_user_email_normalized`).

### catalog.Category

`name: CharField(max_length=100)`, `slug: SlugField(max_length=120,unique=True,allow_unicode=True)`, `ordering=['name']`. ارتباط Product.category به `SET_NULL`, null/blank=True.

### catalog.Product

`seller: ForeignKey(User,PROTECT,related_name='products')`; `category: ForeignKey(Category,SET_NULL,nullable,related_name='products')`; `title: CharField(200)`؛ `description: TextField`؛ `price: DecimalField(12,2,MinValueValidator(0.01))`؛ `image: ImageField(upload_to='products/%Y/%m/',null=True,blank=True)`؛ `sale_type: TextChoices(DIRECT,AUCTION), default=DIRECT`؛ `is_available: BooleanField(default=True)`؛ timestamps از TimeStampedModel. CheckConstraintهای `check_positive_price` و `check_product_sale_type`.

`Product.clean()` برای رکورد قبلی: با Auction یا Order تغییر sale_type رد؛ با Bid یا Order تغییر seller یا price رد. این کنترل **خودکار در save ساده نیست**.

### auctions.Auction/Bid

`Auction.product: OneToOneField(Product,CASCADE,related_name='auction',limit_choices_to={'sale_type':'AUCTION'})`; زمان‌های `start_at`,`end_at`,`finalized_at?`; constraint `check_auction_dates`. `clean()` sale_type صحیح و قفل تغییر product/start/end پس از Bid یا finalized را بررسی می‌کند. `limit_choices_to` ضمانت سطح دیتابیس برای نوع کالای مربوط نیست؛ در عملیات دامنه نیز بررسی شود.

`Bid.auction: ForeignKey(Auction,PROTECT,related_name='bids')`, `bidder: ForeignKey(User,PROTECT,related_name='bids')`, `amount: DecimalField(12,2)` و `created_at(auto_now_add)`. فقط `check_positive_bid_amount` در DB؛ مبلغ > highest، زمان و مالکیت باید در سرویس کنترل شوند.

### orders.Order

`buyer: ForeignKey(User,PROTECT,related_name='orders')`, `product: OneToOneField(Product,PROTECT,related_name='order')`, `winning_bid: OneToOneField(Bid,PROTECT,null=True,blank=True,related_name='resulting_order')`, `order_type=DIRECT|AUCTION`, `status=REGISTERED`, `amount: DecimalField(12,2)`, `created_at`. CheckConstraintها: `check_positive_order_amount`, `check_order_type`, `check_order_status`, `check_order_type_and_winning_bid`.

`Order.clean()` تطابق sale_type، عدم خرید خود، عدم winning_bid برای DIRECT و تطابق قیمت؛ برای AUCTION الزام Bid و تطابق Product/Buyer/Amount را بررسی می‌کند. **این قواعد به‌طور کامل در DB enforce نشده‌اند**.

## ۴. وضعیت‌های داده و قیود سراسری

- فقط یک Order برای Product؛ با رابطه OneToOne در DB.
- فقط یک Auction برای Product؛ با رابطه OneToOne در DB.
- یک Bid فقط می‌تواند به یک Order به‌عنوان winning_bid ارجاع شود.
- هیچ مدل Payment، Delivery، InventoryQuantity، Complaint وجود ندارد؛ Agent حق ساخت خودسرانه آن‌ها را ندارد.
- `Product.is_available=False` می‌تواند سفارش موفق مستقیم، مزایده با برنده یا پایان مزایده بدون برنده را نشان دهد؛ برای تشخیص نتیجه از Order و finalized_at استفاده شود.

## ۵. پیش‌شرط نهایی فاز اول: PostgreSQL

استفاده از PostgreSQL الزام استاد و آماده‌سازی آن پیش از بسته‌شدن فاز اول تصمیم مالک است. ساخت ساختار پایگاه تازه با اجرای migrationهای موجود با انتقال داده از SQLite تفاوت دارد؛ در وضعیت بررسی‌شده انتقال داده کسب‌وکار لازم نیست. هیچ migration حذف، بازنویسی یا squash نمی‌شود.

| گیت | شرط قابل تأیید |
|---|---|
| DB-G01 | SQLite موجود تا تأیید موفقیت PostgreSQL حفظ شود؛ وضعیت حساب مدیر و نیاز احتمالی به نسخه پشتیبان با مالک بررسی شود. |
| DB-G02 | نسخه PostgreSQL/Driver سازگار با Django پروژه انتخاب، نصب و مستند شود. |
| DB-G03 | مقادیر اتصال از محیط امن خوانده شوند؛ کلید/گذرواژه در Git نباشند. |
| DB-G04 | پایگاه PostgreSQL تازه ایجاد و همه Migrationهای موجود به ترتیب وابستگی روی آن اجرا شوند؛ migrationها حذف، بازنویسی یا squash نشوند. |
| DB-G05 | انتقال داده کسب‌وکار در وضعیت بررسی‌شده لازم نیست؛ حفظ حساب مدیر SQLite یا پیشنهاد ساخت superuser جدید در PostgreSQL نیازمند تصمیم مالک است. |
| DB-G06 | خطای مهاجرت ناشی از داده ناسازگار جدا گزارش شود، نه با حذف خودکار ردیف. |
| DB-G07 | `check`, `makemigrations --check --dry-run`, `showmigrations` و آزمون‌های مدل بررسی شوند. |
| DB-G08 | آزمون‌های هم‌زمانی خرید/پیشنهاد/نهایی‌سازی روی PostgreSQL برنامه‌ریزی شوند. |
| DB-G09 | `README.md`, `architecture.md`, `project-scope.md`, `phase1-checklist.md` با تاریخ واقعی انتقال هماهنگ شوند. |
| DB-G10 | نسخه Git و برنامه بازیابی به‌عنوان خط مبنای پایان فاز۱ مشخص شوند. |

**وضعیت راستی‌آزمایی گیت‌ها (`71f4d3f`، `P2-02` `46df0c6` و بررسی پس از Sprint 1 در `2026-12-17`):** انتقال به PostgreSQL 17.12 (`2026-11-24`، کمیت `648b864`) در `auction_marketplace_db` با درایور `psycopg[binary]==3.3.9` و تنظیمات محیطی (`.env` خارج از Git) انجام شده، همه ۳۴ migration خط مبنا و ۲۹ محدودیت دامنه اعمال و بررسی شده‌اند، همه ۴۷ تست پایه پروژه روی `test_auction_marketplace_db` موفق بوده‌اند (`DB-G01` تا `DB-G07` تأیید شده است). برای `DB-G09` و `DB-G10`، مستندات فاز اول در کمیت `71f4d3f` (`README.md`، `architecture.md`، `project-scope.md` و `phase1-checklist.md` روی `main`) تثبیت شده و وضعیت مستقیم `auction_marketplace_restore_check` همراه با شواهد پیشین پشتیبان‌گیری ثبت شده است. همچنین در جریان مهاجرت کنترل‌شده Monorepo به `backend/` (`P2-02` / `PR #2` به کمیت `46df0c6`)، محیط `backend/.env` / `backend/config/settings.py` و گیت‌های `DB-G04` و `DB-G07` (`check`، `makemigrations --check --dry-run`، `showmigrations` با ۳۴ مهاجرت و `47/47` تست) در ساختار جدید `backend/` مجدداً تأیید شده‌اند. در ممیزی `2026-12-17` پس از ادغام Sprint 1 (`PR #59–#78`، `71f867b`)، دستورهای `check_adr001_backend.py`، `manage.py check` و `manage.py makemigrations --check --dry-run` بدون خطا پاس شدند؛ `showmigrations` روی پایگاه آزمون `test_auction_marketplace_db` تمام **۳۶ مهاجرت** (`accounts/0001..0004` + `catalog/0001..0005` + `auctions/0001..0005` + `orders/0001..0004` + `18` مهاجرت داخلی Django) را `[X]` و مجموع **۸۴ تست** (`test --keepdb --verbosity 2`) را موفق نشان داد، درحالی‌که `showmigrations` روی پایگاه توسعه محلی `auction_marketplace_db` همچنان ۳۴ مهاجرت پایه را `[X]` و `accounts.0003`/`0004` را `[ ]` گزارش کرد (بدون اعمال اجباری `migrate` روی داده محلی). گیت `DB-G08` (آزمون‌های هم‌زمانی قفل ردیفی برای خرید/پیشنهاد/نهایی‌سازی) همچنان در محدوده Sprint 3–4 باقی می‌ماند و پس از پیاده‌سازی سرویس‌های مربوط اجرا و تأیید خواهد شد.

## ۶. قوانین تغییر مدل در فاز دوم

هر تغییر درخواست‌شده باید `Model Change Request` داشته باشد: علت مبتنی بر FR/PB یا رفع نقص، سازگاری عقب‌رو، Migration لازم، داده قدیمی، اثر بر admin، test، `data-model.md` و approval. Agent نمی‌تواند به دلیل نیاز UI یک فیلد تکراری `Auction.highest_bid` یا جدول UserRole جدید اضافه کند.

## ۷. مرجع

کد: `Apps/{accounts,catalog,auctions,orders,core}/models.py` و `config/settings.py` در خط مبنای `71f4d3f` (در ساختار مهاجرت‌یافته پس از `P2-02`: `backend/apps/{accounts,catalog,auctions,orders,core}/models.py` و `backend/config/settings.py`)؛ `../data-model.md` و `../architecture.md`. هنگام اختلاف در مشخصات واقعیت کنونی، کد همان نسخه مرجع است؛ درباره **طراحی هدف** باید تصمیم رسمی گرفته شود.
