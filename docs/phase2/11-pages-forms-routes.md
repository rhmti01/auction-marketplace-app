# 11 — موجودی صفحات React، فرم‌ها و قراردادهای مسیر و API

**وضعیت:** DRAFT | **معماری مرجع:** [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md) | **نوع:** سند نیازمندی منطقی رابط و مرزهای API/UI. تصمیم‌های سراسری `DEC-14`, `DEC-15`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33` در Stage 1 (`APPROVED`) بسته شده و قرارداد HTTP اسپرینت ۱ در [openapi.yaml](../contracts/openapi.yaml) قفل شده است؛ مسیرهای اسپرینت ۲–۴ تابع تصمیم‌های باز باقی‌مانده‌اند.

## ۱. اصول سراسری رابط و ارتباط کلاینت–سرور

- رابط کاربری انحصاری فروشگاه به‌صورت SPA با **React، Vite، TypeScript، React Router، Tailwind CSS، shadcn/ui، React Hook Form و Native Fetch API** (و hook/context سبک در صورت نیاز) بر اساس **Figma Design System و Figwright MCP** پیاده‌سازی می‌شود؛ هیچ Django Template کاربری برای فروشگاه ساخته نمی‌شود.
- **Django Admin** (مدیریت دسته‌بندی و نظارت مدیریتی `PB16`) به‌صورت مستقل در رابط Django با موتور داخلی `DjangoTemplates` باقی می‌ماند.
- تعارض جایگزینی Django Templateهای کاربری با React در **`CON-05`** ثبت و همچنان **حل‌نشده** است؛ تا تایید صریح استاد/TA نباید ادعا شود React به‌تنهایی الزام Django Templates را برآورده کرده است.
- یک ساختار ناوبری قابل‌فهم در React Router دسترسی به ثبت‌نام/ورود، فهرست کالا، کالاهای من، سفارش‌های من و مزایده‌های من را فراهم می‌کند؛ جزئیات چیدمان منو و طراحی گرافیکی از Figma و Design System موجود (با Figwright MCP) و تصمیم‌های باز (`DEC-15`) تبعیت می‌کند.
- **دو لایه فرم:** **React Hook Form** مسئول اعتبارسنجی UX و نمایش خطاها در کلاینت است و **Django Forms / ModelForms** در سرور مسئولیت قطعی و نهایی اعتبارسنجی را بر عهده دارند.
- **ارتباط با بک‌اند:** Django Views پاسخ‌ها را با **`JsonResponse`** (بدون DRF) برمی‌گردانند و کلاینت منحصراً از **Native Fetch API** همراه با Session Cookieهای احراز هویت Django و حفاظت CSRF استفاده می‌کند. عملیات تغییر داده (ثبت‌نام، ورود، خروج، ویرایش، ثبت کالا، خرید، پیشنهاد و غیره) باید متد غیرایمن مناسب و هدر/محافظت CSRF داشته باشند؛ با درخواست `GET` هیچ معامله یا تغییری ثبت نشود.
- شناسه فیلدهای مالکیت، `buyer`/`bidder`/`seller`، قیمت نهایی `Order` و وضعیت نهایی مزایده در payloadهای کلاینت قابل‌اعتماد یا قابل‌تغییر نیستند (`ADR-001` §3.1).
- صفحه جزئیات کالا قیمت را بسته به `sale_type` با برچسب مناسب نمایش دهد: «قیمت ثابت» یا «قیمت پایه».
- پیام «سفارش ثبت شد» نباید معادل «پرداخت شد» یا «تحویل داده شد» باشد.
- موبایل و مرورگرهای رایج باید بتوانند فعالیت‌های اصلی را انجام دهند؛ زیباسازی و بهینه‌سازی گسترده رابط React متعلق به فاز چهارم است (با حفظ قالب‌های داخلی Django Admin).

## ۲. جدول صفحات منطقی React، رابط مدیریت و مسئولیت‌های متناظر بک‌اند

*توجه: شناسه‌های صفحه (`ROOT-P01`, `ACC-P01..05`, `CAT-P01..07`, `ORD-P01..04`, `AUC-P01..05`) ثابت می‌مانند. هیچ URL نهایی سمت سرور یا مسیر نهایی React Router در این سند تعیین نشده است (`DEC-28`, `DEC-32`).*

| شناسه صفحه | نقش/گیت | مسئولیت صفحه در React (`frontend/` + React Router) | مسئولیت متناظر بک‌اند (`backend/` Django View + Form + `JsonResponse`) | نوع فعالیت |
|---|---|---|---|---|
| `ROOT-P01` | عمومی | نمایش صفحه اصلی / هدایت یا ارائه فهرست کالا مطابق Design System؛ تصمیم `DEC-15` | در صورت نیاز، تامین داده عمومی فهرست با `JsonResponse` بدون الزام صفحه مجزای Django Template | نمایش (`DEC-15`) |
| `ACC-P01` | مهمان | فرم ثبت‌نام با RHF (`first_name`, `last_name`, `email`, `phone_number`, `password`, `password_confirmation` بدون `username`)؛ هدایت به `/login` پس از موفقیت (`DEC-02`) | `OP-ACC-02` (`POST /api/v1/auth/register/`): اعتبارسنجی یکتایی، نرمال‌سازی ایمیل (`DEC-21`), ۱۱ رقم ASCII (`DEC-22`), ۴ validator رمز (`DEC-PWD-01`) | ایجاد |
| `ACC-P02` | مهمان | فرم ورود با RHF (`identifier` ایمیل یا موبایل، `password`)؛ Fetch + CSRF؛ به‌روزرسانی state و ناوبری سمت کلاینت | `OP-ACC-03` (`POST /api/v1/auth/login/`): احراز هویت با `EmailOrPhoneBackend` (`DEC-01`), Session Cookie و چرخش CSRF (`DEC-33`) | تغییر نشست |
| `ACC-P03` | صاحب حساب | صفحه نمایش پروفایل خود؛ دریافت داده از Fetch و هدایت به `ACC-P02` هنگام پاسخ `AUTH_REQUIRED` | Django View نیازمند احراز هویت نشست؛ خواندن حساب جاری (`request.user`) و سریال‌سازی مجاز در `JsonResponse` | نمایش |
| `ACC-P04` | صاحب حساب | فرم ویرایش پروفایل (`first_name`, `last_name` اجباری و غیرخالی؛ `email`/`phone_number` فقط‌خواندنی `DEC-03`) + فرم تغییر رمز (`DEC-04`) | `OP-ACC-06` (`PATCH /api/v1/auth/me/`) و `OP-ACC-07` (`POST /api/v1/auth/password/change/`) | تغییر |
| `ACC-P05` | کاربر واردشده / خارج‌شده | دکمه/عمل خروج با Fetch POST + CSRF؛ نمایش وضعیت خروج و ناوبری سمت کلاینت در React Router | Django View خروج نیازمند CSRF و متد غیرایمن؛ پایان دادن به نشست جاری (`logout`) و بازگرداندن `JsonResponse` بدون redirect HTML | تغییر نشست |
| `CAT-P01` | عمومی | فهرست، جستجوی متنی عنوان کالا و فیلتر دسته‌بندی در رابط React Router (نام پارامترهای query در API و مسیر کلاینت تا قرارداد لایه دوم باز است: `DEC-24`، `DEC-28`، `DEC-32`)؛ `DEC-05`, `DEC-27` | Django View عمومی خواندنی؛ اعمال جستجوی عنوان + فیلتر دسته + سیاست نمایش کالاهای بسته/صفحه‌بندی (`DEC-05`, `DEC-24`, `DEC-27`) و پاسخ `JsonResponse` | نمایش |
| `CAT-P02` | عمومی/مشروط | جزئیات کالا + نمایش شرطی CTA خرید (`DIRECT`) یا بخش مزایده (`AUC-P01`/`AUC-P02`) بر اساس وضعیت دریافتی از سرور | Django View جزئیات کالا؛ برگرداندن اطلاعات عمومی مجاز محصول، وضعیت مزایده/بالاترین پیشنهاد در صورت نیاز و سطح اقدام مجاز در `JsonResponse` (`DEC-05`, `DEC-10`, `DEC-12`, `DEC-26`) | نمایش |
| `CAT-P03` | کاربر واردشده | فرم ثبت کالا (نمایش مشروط فیلدهای `start_at`/`end_at` برای `AUCTION` و آپلود تصویر) با React Hook Form؛ ارسال `multipart/form-data` یا JSON با Fetch | Django View + Django Form(های) کالا/مزایده؛ تعیین `seller = request.user`، ذخیره اتمیک `Product` یا `Product+Auction` (`C1`) و پاسخ `JsonResponse` (`DEC-09`, `DEC-13`, `DEC-16`, `DEC-20`) | ایجاد |
| `CAT-P04` | فروشنده مالک (احراز هویت‌شده) | فرم ویرایش کالا با React Hook Form بر اساس وضعیت فعلی دریافتی از سرور و مالکیت فروشنده (عملیات عمومی مدیریت در Django Admin `/admin/` باقی می‌ماند و در این صفحه React پیاده نمی‌شود) | Django View + Form ویرایش؛ بررسی مالکیت فروشنده و مجوزهای مصوب بک‌اند، بازبینی هم‌زمان قیدهای `Product.clean()`/`Auction.clean()` پیش از ذخیره و پاسخ `JsonResponse` (`DEC-07`, `DEC-08`, `DEC-17`, `DEC-20`) | تغییر |
| `CAT-P05` | صاحب حساب | صفحه «کالاهای من» با وضعیت، نوع عرضه و دسترسی ویرایش/جزئیات (`DEC-06` در صورت تصویب حذف) | Django View احراز هویت‌شده؛ فیلتر `seller_id == request.user.id` و بازگرداندن لیست کالاهای مالک در `JsonResponse` | نمایش |
| `CAT-P06` | مدیر | **خارج از React SPA:** مدیریت دسته‌بندی و نظارت مدیریتی مستقیماً از طریق رابط **Django Admin** انجام می‌شود | **Django Admin** (`/admin/`) با کلاس‌های `CategoryAdmin` و سایر ModelAdminها و موتور داخلی `DjangoTemplates` | Django Admin |
| `CAT-P07` | عمومی | نمای/صفحه نتایج جستجو در React Router (قابل ادغام در `CAT-P01`) | پوشش‌داده‌شده توسط endpoint جستجو/فهرست `catalog` با `JsonResponse` | نمایش |
| `ORD-P01` | خریدار مجاز | صفحه تأیید خرید مستقیم (`G09-T03` ص ۱۱: نمایش مشخصات کالا، قیمت ثابت و امکان ثبت درخواست) و سپس نمایش نتیجه موفق یا خطا؛ طراحی جریان در `DEC-11` | Django View خرید مستقیم (`C2`)؛ دریافت شناسه کالا در درخواست POST با Fetch + CSRF، قفل ردیف `Product` در PostgreSQL، ساخت `Order(DIRECT)` با `Product.price` سرور، بستن عرضه و بازگرداندن `JsonResponse` (`DEC-11`, `DEC-14`) | نمایش/تغییر |
| `ORD-P02` | صاحب حساب | صفحه «سفارش‌های خرید من» در React | Django View احراز هویت‌شده؛ فهرست `Order`های `buyer_id == request.user.id` در `JsonResponse` (`DEC-27`) | نمایش |
| `ORD-P03` | فروشنده | صفحه «سفارش‌های فروش من» در React با اطلاعات مجاز خریدار (`DEC-26`) | Django View احراز هویت‌شده؛ فهرست `Order`های `product.seller_id == request.user.id` در `JsonResponse` (`DEC-26`, `DEC-27`) | نمایش |
| `ORD-P04` | خریدار یا فروشنده مجاز سفارش | صفحه جزئیات سفارش محافظت‌شده در React برای خریدار یا فروشنده مجاز (مدیریت خطای عدم دسترسی `PERMISSION_DENIED` بدون افشای داده؛ نظارت مدیریتی staff در Django Admin `/admin/` باقی می‌ماند) | Django View احراز هویت‌شده؛ بررسی مالکیت `buyer`/`seller` و برگرداندن داده مجاز سفارش در `JsonResponse` (`DEC-14`, `DEC-26`) | نمایش |
| `AUC-P01` | عمومی/مشروط | بخش وضعیت، قیمت پایه، زمان شروع/پایان و بالاترین پیشنهاد مزایده در `CAT-P02` (در قالب کامپوننت React) | تامین داده وضعیت لحظه‌ای سرور و بالاترین `Bid` در پاسخ `JsonResponse` جزئیات محصول/مزایده (`DEC-10`, `DEC-16`) | نمایش در `CAT-P02` |
| `AUC-P02` | پیشنهاددهنده مجاز | فرم ثبت پیشنهاد (`amount`) با React Hook Form داخل/کنار `CAT-P02`؛ ارسال با Fetch POST + CSRF؛ به‌روزرسانی وضعیت پس از پاسخ | Django View + Django Form ثبت `Bid` (`C3`)؛ اعتبارسنجی سرور و قفل `Auction` در PostgreSQL و بازگرداندن `JsonResponse` شامل وضعیت تازه در موفقیت یا تعارض | تغییر |
| `AUC-P03` | کاربر مجاز | نمایش تاریخچه پیشنهادها طبق مجوز و سیاست انتشار عمومی (`DEC-10`, `DEC-25`) | Django View تاریخچه `Bid`؛ فیلتر و پوشاندن هویت مطابق نقش کاربر و سیاست `DEC-10`/`DEC-25` در `JsonResponse` | نمایش |
| `AUC-P04` | فروشنده | صفحه «مزایده‌های من» در React (مرتبط با `CAT-P05`) | Django View احراز هویت‌شده؛ مزایده‌های کالاهای `request.user` با تعداد پیشنهاد، بیشترین مبلغ و وضعیت در `JsonResponse` | نمایش |
| `AUC-P05` | کاربر مجاز | نمایش نتیجه نهایی مزایده (برنده / بدون برنده / در انتظار نهایی‌سازی) با تفکیک از «فروخته‌شده» (`DEC-12`) | Django View نتیجه مزایده؛ خواندن وضعیت قطعی سرور (`finalized_at` و `Order` مجاز) در `JsonResponse` (`DEC-12`, `DEC-30`) | نمایش |

صفحه تأیید خرید مستقیم (`ORD-P01`) طبق G09-T03 ص ۱۱ باید مشخصات کالا و مبلغ را نمایش دهد و امکان ثبت درخواست را فراهم کند؛ ساختار مسیر و گام‌های رابط React آن در `DEC-11` و لایه فنی باز است.

## ۳. جزئیات فرم‌ها (React Hook Form در برابر Django Forms)

در هر فرم کاربری، **React Hook Form** تنها اعتبارسنجی اولیه UX و نگاشت خطاهای بازگشتی را انجام می‌دهد و **Django Form / ModelForm** مرجع قطعی اعتبارسنجی سمت سرور است.

| فرم منطقی | ورودی کاربر (React Hook Form → درخواست Fetch) | فیلدهای تعیین/تاییدشده توسط سرور (Django Form + View) | مالک اعتبارسنجی و تصمیم باز |
|---|---|---|---|
| `FORM-ACC-REGISTER` | `first_name`, `last_name`, `email`, `phone_number`, `password`, `password_confirmation` | `id`, `username` داخلی (`MCR-001`), `is_active`, هش رمز، نرمال‌سازی ایمیل (`DEC-21`)، ۱۱ رقم ASCII (`DEC-22`) | `06`, `MCR-001`, `DEC-02/21/22/PWD-01` (`APPROVED`) |
| `FORM-ACC-LOGIN` | `identifier` (ایمیل یا تلفن), `password` | `request.user`, Session Cookie، چرخش CSRF (`rotate_token`) | `06`, `DEC-01/33` (`APPROVED`) |
| `FORM-ACC-PROFILE` | `first_name`, `last_name` (اجباری و غیرخالی) | `user.id`, قفل `email`/`phone_number` و فیلدهای امنیتی | `06`, `DEC-03` (`APPROVED`) |
| `FORM-ACC-PASSWORD-CHANGE` | `current_password`, `new_password`, `new_password_confirmation` | `update_session_auth_hash`, چرخش CSRF، ۴ validator رمز | `06`, `DEC-04/PWD-01` (`APPROVED`) |
| `FORM-CAT-CREATE-DIRECT` | `title`, `description`, `price`, `image?`, `category?`, `sale_type=DIRECT` (`multipart/form-data` در وجود فایل) | `seller = request.user`, `is_available=True`, `created_at` | `07` و `DEC-13/20` |
| `FORM-CAT-CREATE-AUCTION` | فیلدهای کالا + `start_at`, `end_at`, `sale_type=AUCTION` | `seller = request.user`, `finalized_at=None`, ساخت اتمیک `Product+Auction` | `07`/`09` و `DEC-09/13/16/20` |
| `FORM-CAT-EDIT` | فیلدهای مجاز در وضعیت فعلی | `seller` و فیلدهای قفل‌شده پس از `Auction`/`Bid`/`Order` | `07` و `DEC-07/08/20` |
| `FORM-ORD-PURCHASE` | `product` از صفحه تأیید `ORD-P01` | `buyer = request.user`, `amount = Product.price`, `order_type=DIRECT`, `status=REGISTERED` | `08` و `DEC-11/20/35` |
| `FORM-AUC-BID` | `auction` و `amount` (مبلغ پیشنهادی کاربر) | `bidder = request.user`, `created_at`, تایید در برابر پایه/بالاترین پیشنهاد و زمان سرور | `09` و `DEC-20` |
| `FORM-CAT-SEARCH` | متن جستجوی عنوان کالا؟ و انتخاب دسته‌بندی؟ (نام پارامترهای API/query و صفحه‌بندی تا قرارداد لایه دوم باز است) | مجوز نمایش عمومی و سیاست کالاهای بسته | `07` و `DEC-05/24/27/28/32` |

**تطابق با قرارداد لایه دوم:** مسیرهای و پاکت‌های اسپرینت ۱ (`DEC-14/15/28/31/32/33` `APPROVED`) در [docs/contracts/openapi.yaml](../contracts/openapi.yaml) تثبیت شده‌اند؛ مسیرهای اسپرینت ۲–۴ تابع بسته‌شدن تصمیم‌های باز باقی‌مانده‌اند.

## ۴. رفتار صفحه React بر اساس وضعیت دریافتی از سرور

### جزئیات `DIRECT` (`CAT-P02` / `ORD-P01`)

| وضعیت سرور در `JsonResponse` | اطلاعات نمایشی در React | اقدام مجاز در UI (و کنترل نهایی سرور) |
|---|---|---|
| `available` و کاربر غیرمالک واردشده | قیمت ثابت، مشخصات کالا | نمایش مسیر رفتن به تأیید/ثبت خرید |
| `available` و مهمان | مشخصات عمومی | نمایش راه ورود (`ACC-P02`)؛ بدون خرید خودکار پس از ورود |
| `available` و مالک | مشخصات + دسترسی به `CAT-P04` | غیرفعالسازی/ممنوعیت خودخرید؛ سرور نیز درخواست را رد می‌کند |
| `unavailable` و دارای `Order` | وضعیت بسته / معامله ثبت‌شده | خرید مجدد ممنوع |
| `unavailable` بدون `Order` | وضعیت غیرقابل‌معامله / ناسازگار | پیام صحیح؛ هرگز به‌دروغ «فروخته‌شده» نمایش داده نشود |

### جزئیات `AUCTION` (`CAT-P02` / `AUC-P01` / `AUC-P02`)

| وضعیت منطقی سرور | اطلاعات نمایشی در React | اقدام مجاز در UI (و کنترل نهایی سرور) |
|---|---|---|
| `NOT_STARTED` | قیمت پایه و زمان شروع | ثبت `Bid` ممنوع |
| `ACTIVE` | پایه، بالاترین پیشنهاد یا «هنوز پیشنهادی ثبت نشده»، زمان پایان | ارسال `Bid` فقط برای کاربر غیرمالک واردشده؛ بازبینی نهایی در سرور |
| `ENDED_PENDING` | «پایان مهلت؛ در انتظار نتیجه» | ثبت `Bid` ممنوع |
| `FINISHED_WITH_WINNER` | نتیجه قطعی و مبلغ مجاز (`DEC-12`) | لینک جزئیات `Order` برای برنده/فروشنده مجاز (`ORD-P04`) |
| `FINISHED_NO_WINNER` | «پایان بدون برنده» | ثبت `Bid` ممنوع؛ بدون ادعای فروش یا `Order` |

## ۵. خطاها و نمایش در رابط کاربر

در خطای اعتبارسنجی، خطاهای فیلدی Django Form به فیلدهای React Hook Form نگاشت و خطای عمومی در پیام فرم نمایش داده می‌شوند؛ در نبود منبع یا خطای دسترسی، پاسخ امن بدون افشای داده خصوصی ارائه و صفحه خطای مناسب در React نمایش داده می‌شود؛ در `AUTH_REQUIRED`، کلاینت کاربر را به صفحه ورود هدایت می‌کند بدون تکرار خودکار عملیات معامله؛ در خطای رقابت (`CONCURRENT_CONFLICT`)، UI وضعیت تازه کالا یا بالاترین پیشنهاد را از سرور بازخوانی و نمایش می‌دهد؛ در خطای DB پیام عمومی نمایش داده می‌شود. ساختار پاکت `JsonResponse` و کدهای HTTP (`DEC-14` و `DEC-31` `APPROVED`) در [openapi.yaml](../contracts/openapi.yaml) ثبت شده‌اند. خطاهای مرجع در `12-validation-errors.md` قرار دارند.

## ۶. عناصر و استاندارد UI مشترک (`frontend/`)

به‌موجب `ADR-001`، طراحی بصری و مؤلفه‌های رابط کاربری با **Figma و Design System موجود (از طریق Figwright MCP)** و با ابزارهای **Tailwind CSS و shadcn/ui** ساخته می‌شوند. اجزای پایه مشترک شامل: `AppShell / NavigationHeader`, `AuthGate / ProtectedRoute`, `Alert / FormFieldError`, `ProductCard`, `ProductDetailSection`, `AuctionStatusBadge`, `BidHistoryTable`, `EmptyState` و `ConfirmPurchaseFlow` هستند؛ جزئیات پیاده‌سازی هر کامپوننت در لایه طراحی UI/UX از روی Figma تثبیت و بهینه‌سازی گسترده آن به فاز چهارم موکول می‌شود.

## ۷. ملاحظات فازهای بعد

- تأیید ایمیل ثبت‌نام (`CON-02`): **فاز ۴**؛ در فاز ۲ نباید کارکرد ثبت‌نام/ورود را بدون مصوبه مسدود کند.
- Custom Managerها، مدیریت پیشرفته Cookie/Session و Logging گسترده: **فاز ۳**؛ استفاده از Django Session Auth و CSRF در فاز ۲ به‌عنوان زیرساخت ارتباط React با Django الزامی است (توپولوژی `DEC-33` در Stage 1 `APPROVED` شده است).
- **Native Fetch API:** طبق `ADR-001` سازوکار اجباری ارتباط React با Django است؛ با این حال این امر مجوزی برای افزودن امکانات امتیازی دیگر (مثل Countdown زنده، کالاهای مشابه، Pagination امتیازی خارج از `DEC-27` یا داشبورد تحلیلی) به فاز دوم نیست مگر با تصمیم مصوب جداگانه.

## ۸. معیار آماده‌بودن طراحی فنی صفحات و قرارداد API (لایه دوم)

پیش از ساخت صفحات واقعی React یا Viewهای نهایی Django برای هر بخش، موارد زیر (که **هنوز تکمیل‌نشده و در انتظار بستن `DEC`های مربوط‌اند**) باید در سند طراحی فنی لایه دوم نسخه‌بندی و `APPROVED` شوند:

1. **مسیرهای کلاینت (`frontend/`):** مسیر React Router، گیت دسترسی (`Guest` / `Auth` / `Owner`)، کامپوننت صفحه منطبق با Figma (مرجع Figwright)، طرح فیلدهای React Hook Form و نگاشت خطا.
2. **قرارداد بک‌اند (`backend/`):** URL pattern و namespace نهایی Django (`DEC-28`/`DEC-32`)، متد HTTP مجاز، کلاس View و کلاس Django Form / ModelForm، سرویس تراکنشی و مرز مجوز/مالکیت.
3. **قرارداد تبادل JSON و خطا (`DEC-14`/`DEC-31`):** شکل دقیق بدنه درخواست (JSON یا `multipart/form-data`)، شکل دقیق `JsonResponse` موفقیت و خطا، و جدول کدهای HTTP.
4. **امنیت نشست و CSRF (`DEC-33`):** الزام نشست، کنترل `CsrfViewMiddleware` و رفتار ناوبری کلاینت در پاسخ‌های احراز هویت.
5. **مالکیت یکپارچه‌سازی و تست‌ها:** تفکیک مالک (`rhmti01` / توسعه‌دهنده بک‌اند) و سناریوهای پذیرش (`AC-*`) در تست‌های Django و Vitest/RTL/Playwright.

تا وقتی این قراردادها در لایه دوم تکمیل و تصویب نشده‌اند و تصمیم‌های `DEC` مسدودکننده در `04` بسته نشده‌اند، Agent حق حدس یا نام‌گذاری قطعی URL و ساختار JSON را ندارد.
