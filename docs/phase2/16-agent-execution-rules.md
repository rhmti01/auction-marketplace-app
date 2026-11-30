# 16 — پروتکل ایمن و قابل‌ردیابی توسعه Agentic AI

**وضعیت:** DRAFT | **این سند فعلاً برای تنظیم پروتکل است و مجوز کدنویسی نمی‌دهد.**

## ۱. نقش Agent

در مرحله تحلیل: خواندن منابع و گزارش اختلاف؛ در مرحله طراحی: پیشنهاد قراردادهای قابل‌تأیید؛ در مرحله اجرا: فقط وظیفه **مصوب و محدود**. Agent حق تبدیل حدس به تصمیم قطعی، اختراع endpoint، فیلد مدل، ساختار پاسخ JSON یا قانون کسب‌وکار، تولید اپلیکیشن جدید یا تغییر پایگاه داده خودسرانه ندارد.

## ۲. توالی اجباری پیش از هر تسک

1. [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md)، `docs/phase2/README.md`، `00-master-spec.md` و `01-feature-inventory.md` را بخوان (و در آینده پس از ایجاد فایل‌های زمان‌اجرای Agent Kit مطابق معماری `P2-03B`، ابتدا سند نقطه‌ورود مشترک ریشه و Rules/Skills فعال را مرور کن).
2. Feature ID، BR ID، owner app، FR/PB و AC و شماره GitHub Issue مرتبط را پیدا کن.
3. `04-open-decisions.md` را برای تصمیم‌های موثر بررسی کن؛ اگر OPEN است `BLOCKED_BY_DECISION` اعلام و کد را تغییر نده.
4. گیت قبلی در `15` و پیش‌نیازهای ساختاری Monorepo باید PASS باشند.
5. فقط اسناد مرتبط با همان app/لایه و `10/11/12/13/14` را بخوان.
6. با سورس واقعی فعلی بررسی کن که فرض Baseline (از جمله چیدمان فعلی `backend/` پس از `P2-02` / `46df0c6` در برابر اسناد) هنوز برقرار است؛ اگر ناسازگار شد گزارش بده.
7. فقط پس از approval سند طراحی فنی و تعریف تسک/Issue مصوب، محدوده و فایل‌های مجاز قفل شوند.

## ۳. قالب استاندارد تسک اجرایی آینده

```yaml
Task-ID: P2-<LAYER-OR-APP>-<NNN>
GitHub-Issue: "#<issue-number>"
Title: <عنوان دقیق>
Phase: 2
Feature-IDs: [ACC-01]
Requirement-IDs: [PB01, FR-01]
Business-Rules: [BR-01]
Owner-Scope: backend | frontend | shared-contract
Owner-App: accounts
Branch-Target: main              # شاخه ویژگی → PR به main؛ بدون شاخه‌های پشته‌ای
Dependencies: [GATE-0]
Documentation-Status: APPROVED
Allowed-Files: []                # قبل از اجرا باید دقیق پر شود
Forbidden-Files: []              # قبل از اجرا باید دقیق پر شود
Inputs: []                       # فیلدها، شکل داده و منبع معتبر
Outputs: []                      # نتیجه UI/API/DB/Contract
Preconditions: []
Postconditions: []
Error-Cases: []
Security-Constraints: []         # شامل Session/CSRF و Server Authority
Database-Impact: NONE            # یا درخواست تغییر مدل تأییدشده
Cross-App-Impact: []
Acceptance-Criteria: [AC-01]
Verification-Commands: []        # فقط فرمان‌های امن و مجاز
Rollback-Plan: <شرح>
Documentation-To-Update: []
Decision-References: []
Owner-Approval: REQUIRED
```

این یک **قالب** است، نه تسک قابل‌اجرا؛ همه فیلدهای `[]` و placeholderها باید پیش از شروع تکمیل شوند. مرجع اصلی پیگیری و اولویت تسک‌ها **GitHub Issues و GitHub Projects** خواهند بود.

## ۴. محدوده تغییر، محافظت از Baseline و گردش کار Git

- فاز ۱ با PostgreSQL 17.12 در کمیت `71f4d3f` بسته شده است؛ تغییر مدل یا Migration نیازمند درخواست رسمی (`Model Change Request`) و تایید است. هیچ migration نباید حذف، بازنویسی یا squash شود و ۴۷ تست موجود باید در هر گام حفظ شوند.
- تغییر `backend/config/settings.py`، `backend/config/urls.py`، مدل‌ها، Migrationها، `docs/processes/` یا ساختار ریشه (`backend/` / `frontend/`) از طریق یک تسک feature معمولی مجاز نیست مگر در `Allowed-Files` صریحاً تصویب شده باشد.
- با تکمیل مهاجرت `backend/` در `P2-02` (`PR #2` / `46df0c6`)، ساختار `backend/` تثبیت شده است و هیچ Agent حق جابه‌جایی مجدد فایل‌های `backend/` یا ایجاد خودسرانه `frontend/` را ندارد.
- Agent بخش `accounts` حق دست‌کاری logic `orders`/`auctions` را ندارد؛ تغییر قرارداد مشترک API یا بین‌اپی نیازمند integration task مصوب است.
- هیچ Agent حق حذف سوابق، reset DB، fake migration یا حذف constraints برای رفع خطا را بدون تصمیم صریح ندارد.
- اطلاعات رمز و secret نباید در پاسخ، Log عمومی، commit یا فایل نمونه وارد شود.
- عملیات HTTP GET نباید سفارش، Bid یا تغییر وضعیت ایجاد کند؛ عملیات تغییر وضعیت باید محافظت CSRF و احراز هویت معتبر داشته باشند.
- **مدل شاخه‌بندی:** فقط feature branch از `main` و Pull Request به `main` با بازبینی انسانی مجاز است؛ **ساخت شاخه‌های پشته‌ای فازها (stacked phase branches) ممنوع است.**

## ۵. اصل یک منبع حقیقت و رابطه با Agent Kit آینده

| موضوع | مرجع اصلی |
|---|---|
| تصمیم معماری Monorepo + React + Django | [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md) |
| هدایت اجرایی Agentها و مرز مخزن (آینده) | معماری پیشنهادی Agent Kit در `../engineering/agent-system/` (`P2-03B`: نقطه‌ورود ریشه تحت `DEC-AG-01` `PROPOSED`، Rules، Agent Skills، Workflow Specs قابل‌حمل، آداپتورهای Antigravity و مانیفست‌های کشف — *فایل‌های زمان‌اجرا هنوز ایجاد نشده‌اند و صرفاً به مراجع حقیقت ارجاع می‌دهند*) |
| مدیریت و اولویت تسک‌ها | GitHub Issues و GitHub Projects |
| فازهای استاد | PDF استاد و نگاشت `00-master-spec.md` |
| نیازمندی عملکردی | IEEE 830 + `00/01` و تصمیمات مصوب |
| مدل موجود | سورس واقعی `models.py` و `../data-model.md` |
| فرآیند خرید/مزایده | `../processes` و BRهای `02` |
| تصمیم‌های اختلافی و انطباق درسی | `04-open-decisions.md` (از جمله `CON-05`) |
| مجوزها | `03-roles-permissions.md` |
| مرز cross-app و Backend↔Frontend | `10-cross-app-contracts.md` |
| نام API/مسیرهای React/فرم‌ها پس از طراحی | نسخه `APPROVED` آینده از `11` و طراحی فنی لایه دوم |
| معیار پذیرش | `14-acceptance-criteria.md` |

رابطه با Agent Kit آینده: فایل‌های زمان‌اجرای Agent Kit بر اساس معماری `P2-03B` (شامل نقطه‌ورود پیشنهادی ریشه، Rules، Agent Skills، Workflow Specs قابل‌حمل — متمایز از `.agents/workflows/` منسوخ و Antigravity Dynamic Workflows — و آداپتورهای Antigravity که در گام‌های مجزا پس از تصویب تصمیم‌های `DEC-AG-*` آماده می‌شوند و اکنون نباید ساخته شوند) لایه راهبری عملیاتی Antigravity برای هر دو توسعه‌دهنده (`rhmti01` و توسعه‌دهنده بک‌اند) خواهند بود؛ آن فایل‌ها باید به `ADR-001` و `docs/phase2/*` ارجاع دهند و حق تناقض یا دورزدن قفل‌های `04-open-decisions.md` را ندارند.

در صورت تناقض باید **منبع، متن دو ادعا و اثر تصمیم** گزارش شود؛ هرگز یکی را در سکوت نادیده نگیر.

## ۶. روال Agent برای یک تسک (وقتی اجرا مجاز شد)

**Read → Scope → Decision Check → Design Check → Minimal Change → Review Diff → Verify → Update Documentation → Report**.

- قبل از edit یک فهرست دقیق فایل‌های در معرض تغییر ارائه کن.
- حداقل تغییر لازم؛ از refactor نامرتبط و تغییر رفتار بدون نیاز دوری کن.
- قبل از اجرای فرمان‌های DB، ماهیت خواندنی یا نوشتنی بودن را بررسی کن؛ اجرای migration/reset/seed روی دیتای ناآشنا بدون approval ممنوع.
- پس از edit، diff را بر اساس قرارداد داده، مجوز، CSRF و مرز مجاز فناوری‌ها مرور کن.
- آزمون/بررسی واقعی را گزارش کن؛ هرگز بدون اجرا ادعای PASS نکن.
- با شکست، علت را دسته‌بندی کن؛ workaround مخفی نده.

## ۷. شرایط توقف خودکار

`BLOCKED_BY_DECISION` برای DEC باز؛ `BLOCKED_BY_DEPENDENCY` برای Gate قبلی ناتمام؛ `BASELINE_MISMATCH` برای تفاوت سورس با مدل/چیدمان مستند؛ `SCOPE_VIOLATION` برای نیاز به فایل ممنوع یا فناوری خارج از لیست مجاز؛ `UNVERIFIED_RESULT` برای ناتوانی در اجرای تست؛ `DATA_RISK` برای احتمال حذف/تغییر داده واقعی. با هرکدام **قبل از نوشتن تغییر خطرناک** متوقف و شواهد را ارائه کن.

## ۸. مرز اجرا برای هر لایه و اپلیکیشن

| بخش / مرحله | فقط مسئولیت این بخش | نیازمند قرارداد مشترک |
|---|---|---|
| `backend/accounts` | User/Django Forms/Session Auth/CSRF/profile JSON Views | قرارداد پاکت خطا/API و سیاست `DEC-01..04,21,22,31..33` |
| `backend/catalog` | Product/Category/Django Forms/JSON Views | ایجاد اتمیک Auction در عملیات ترکیبی، بدون کد تکراری |
| `backend/orders` | خرید مستقیم/Order JSON Views و نمایش سوابق | قرارداد Order(AUCTION) برای Finalize |
| `backend/auctions` | Bid/Finalize/Scheduler و JSON Views | تعامل اتمیک با Order و Product |
| `frontend/` (`rhmti01` / UI) | صفحات React Router، کامپوننت‌های Tailwind/shadcn/ui منطبق با Figma (Figwright MCP)، React Hook Form، Fetch (`credentials`, CSRF) | قرارداد `APPROVED` لایه دوم از API، خطاها (`DEC-14/31`) و مسیرها (`DEC-28/32`) |

توسعه‌دهنده اول (`rhmti01`) پیش از پیوستن توسعه‌دهنده دوم به بک‌اند، آماده‌سازی ساختار Monorepo، اسناد معماری و قراردادهای پایه را پیش می‌برد؛ طراحی و تغییر هم‌زمان دو سوی قرارداد بدون تسک مشترک ممنوع است.

## ۹. الزامات گزارش پایان تسک

- Task ID، شماره GitHub Issue و branch/diff مرتبط (بدون commit/push خودسرانه اگر منع شده باشد).
- فایل‌های تغییرکرده و علت تغییر.
- FR/PB/BR/AC تحت پوشش.
- تصمیم‌های مصوب استفاده‌شده.
- بررسی runtime/test اجراشده با نتیجه واقعی و محیط/DB/فرانت‌اند مربوط.
- اثرات جانبی/ریسک/محدودیت‌ها.
- اسناد به‌روزرسانی‌شده.
- وضعیت نهایی: `PASS / PARTIAL / BLOCKED / FAILED` و گیت بعدی.

## ۱۰. ممنوعیت‌های صریح

- افزودن Payment/Wallet/Shipment یا امکانات امتیازی تاییدنشده به دامنه فاز دوم بدون تصمیم مصوب.
- استفاده از **Django REST Framework (DRF)** در بک‌اند، یا استفاده از **Next.js، Redux، Zustand، TanStack Query** و وابستگی‌های غیرضروری در فرانت‌اند.
- ساخت Django Templateهای کاربری برای فروشگاه (قالب‌های داخلی Django Admin باید دست‌نخورده حفظ شوند).
- اختراع endpoint، نام URL، ساختار پاسخ JSON، فیلد مدل یا قانون کسب‌وکار پیش از تصویب رسمی در `04-open-decisions.md` و لایه دوم.
- کشاندن قابلیت‌های فاز سوم (Custom Managerها، Session/Cookie پیشرفته، Logging فراگیر) یا فاز چهارم (تأیید ایمیل، بهینه‌سازی گسترده، امکانات امتیازی) به فاز دوم بدون مصوبه.
- ساخت UserRoleهای جداگانه buyer/seller بدون مصوبه.
- نگهداری highest_bid تکراری در مدل به بهانه سرعت بدون تحلیل مصوب.
- تبدیل `is_available=False` به «فروخته شد» بدون بررسی Order/Finalize.
- پذیرش Bid از seller یا خارج از زمان.
- ثبت چند Order برای یک Product.
- ذخیره قیمت، فروشنده یا خریدار سفارش از payload مرورگر.
- اجرای کار پس‌زمینه ناموجود را به‌عنوان انجام‌شده گزارش‌کردن.
- تفسیر `DRAFT` یا `PROPOSED` به‌عنوان دستور پیاده‌سازی، یا بستن خودکار تصمیم‌های `OPEN`.

## ۱۱. تاریخچه `P2-01` / `P2-02` و وضعیت پیش از کدنویسی ویژگی‌ها

فاز اول روی PostgreSQL 17.12 در کمیت تاریخی `71f4d3f` بسته و تایید شده است. هم‌ترازی مستندات لایه اول (`P2-01A` `fcc85f5`، `P2-01B.1` `cc26446`، `P2-01B.2` `4759fa4` و `P2-01C`) در `PR #1` (`9df6432`)، مهاجرت کنترل‌شده Django به `backend/` (`P2-02`) در `PR #2` (`46df0c6`) و بسته معماری Agent System (`P2-03B`) در `PR #3` (`b219b9d`) و `PR #4` (`2f73b26`) به `main` ادغام شده‌اند. در وضعیت فعلی، ساختار `backend/` روی `main` مستقر است اما ساخت `frontend/`، راه‌اندازی `.github/` CI و قالب‌ها، پیاده‌سازی فایل‌های زمان‌اجرای Agent Kit (منوط به تصویب‌های `DEC-AG` باقی‌مانده)، بسته‌شدن تصمیم‌های مسدودکننده در `04-open-decisions.md` و تصویب قراردادهای فنی لایه دوم هنوز انجام نشده‌اند. ترتیب مجاز بعدی پیش از شروع توسعه عمودی `accounts → catalog → orders → auctions` عبارت است از: تکمیل زیرساخت CI/قالب‌های GitHub و استقرار زمان‌اجرای Agent Kit (پس از تصویب‌های مربوط) ← بستن تصمیم‌های مسدودکننده در `04-open-decisions.md`، راه‌اندازی `frontend/` و تصویب قراردادهای فنی لایه دوم ← ورود کنترل‌شده به گیت‌های توسعه ویژگی. بدون گذر از گیت مربوط، هیچ Agent نباید وارد تغییر کد فاز دوم شود.
