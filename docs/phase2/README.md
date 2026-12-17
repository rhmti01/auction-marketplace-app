# راهنمای مجموعه مستندات فاز دوم — Auction Marketplace

> **وضعیت مجموعه:** `DRAFT` — قابل‌استفاده برای تحلیل، نه مجوز اجرای خودکار کد.  
> **هدف:** مستندسازی صفر تا صد نیازمندی‌ها و قراردادهای فاز دوم تحت معماری Monorepo ([ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md)) به ترتیب `accounts → catalog → orders → auctions`.
>
> **محدوده:** فقط مستندات؛ این بسته هیچ فایل سورس، مدل، Migration، تنظیمات یا پایگاه داده‌ای را تغییر نمی‌دهد.

## شروع سریع

1. [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md) و `00-master-spec.md` را بخوانید تا معماری هدف (`backend/` Django Views/Forms/`JsonResponse` + `frontend/` React)، محدوده، تعاریف و سلسله‌مراتب منابع را بدانید.
2. `01-feature-inventory.md` و `02-business-rules.md` را برای شناسه‌های ویژگی و قواعد قطعی بخوانید.
3. پیش از هر کار روی یک ویژگی، `04-open-decisions.md` را بررسی کنید؛ موارد باز (`OPEN`) و تعارض‌های ردیابی‌شده (`CON-05`) مانع طراحی قطعی وابسته به خود هستند.
4. `05-database-contract.md` را به‌عنوان توصیف مدل **موجود در خط مبنای تاریخی `71f4d3f`** (منتقل‌شده به `backend/` پس از `P2-02`) بخوانید، نه مجوز تغییر مدل‌ها.
5. فقط یک اپلیکیشن را به‌ترتیب `06 → 07 → 08 → 09` بررسی کنید.
6. قراردادهای مشترک، رابط، خطا، داده نمونه و پذیرش در `10` تا `14` قرار دارند.
7. زمان‌بندی و قواعد Agent در `15` و `16` آمده‌اند.

> **وضعیت هم‌ترازی (`P2-01` و `P2-02` و وضعیت پس از Sprint 1):** هم‌ترازی لایه اول مستندات فاز دوم با [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md) طی گام‌های `P2-01A` (`fcc85f5` — مبنای معماری و حاکمیت)، `P2-01B.1` (`cc26446` — قراردادهای رابط و API)، `P2-01B.2` (`4759fa4` — مشخصات ویژگی‌ها و پذیرش)، و `P2-01C` انجام شده و در `PR #1` (`9df6432`) به `main` ادغام شده است؛ همچنین مهاجرت بک‌اند به `backend/` (`P2-02`، منوط به `DEC-34`) در `PR #2` (`46df0c6`) و معماری پیشنهادی Agent System (`P2-03B`) در `PR #3` (`b219b9d`) و `PR #4` (`2f73b26`) ادغام شده‌اند. در ادامه، زیرساخت‌های `.github/` (`P2-03A`)، اسکلت `frontend/` (`P2-04`) و زمان‌اجرای Agent Kit (`P2-05`) به `main` ادغام شدند، در Stage 1/2 تصمیم‌های Sprint 1 و `MCR-001` استراتژی A در [04-open-decisions.md](04-open-decisions.md) تصویب و قرارداد HTTP اسپرینت ۱ در [openapi.yaml](../contracts/openapi.yaml) قفل شد (`PR #14`, `PR #15`)، حاکمیت Stage 3 (`G6`) در `PR #16`/`PR #17`/`PR #34` بسته شد و پیاده‌سازی Sprint 1 (`PB01`–`PB04` شامل `PR #59`–`#78`؛ ۲۴ Issue بسته و Milestone #1 بسته‌شده در `2026-12-17`) در `main` ادغام گردید. تصمیم‌های Sprint 2–4، `DEC-AG-05/07/09` و `CON-05` همچنان `OPEN`/`PROPOSED` هستند و Stage 4 (`G7`) و Stage 5 (`G8`) طبق سیاست Fast-Track به اسپرینت‌های بعدی موکول شده‌اند. همچنین [چک‌لیست تحویل فاز اول](../phase1-checklist.md) یک سند تاریخی از خط مبنای پایان فاز اول (`71f4d3f`) است و بدون تغییر حفظ می‌شود.

## فهرست اسناد و مالکیت حقیقت

| فایل | موضوع و مالکیت | وضعیت |
|---|---|---|
| `../adr/ADR-001-monorepo-react-django-architecture.md` | تصمیم معماری Monorepo (Django JSON/Forms + React) و مرزهای فنی | DRAFT (معماری مصوب مالک) |
| `00-master-spec.md` | محدوده/تعاریف/مرجع تصمیم‌ها و هم‌ترازی معماری | DRAFT |
| `01-feature-inventory.md` | فهرست PB01–PB16، FR01–FR21 و شناسه ویژگی‌های داخلی | DRAFT |
| `02-business-rules.md` | قواعد سراسری معامله و چرخه عمر | DRAFT |
| `03-roles-permissions.md` | نقش‌ها و ماتریس اختیار | DRAFT |
| `04-open-decisions.md` | ابهام‌ها، تعارض‌ها (`CON-01..05`)، گزینه پیشنهادی غیرمصوب و قفل‌ها | DRAFT |
| `05-database-contract.md` | قرارداد استفاده از مدل‌ها و پایان فاز اول | DRAFT |
| `06-accounts-spec.md` | ACC-01 تا ACC-05 | DRAFT |
| `07-catalog-spec.md` | CAT-01 تا CAT-08 | DRAFT |
| `08-orders-spec.md` | ORD-01 تا ORD-07 | DRAFT |
| `09-auctions-spec.md` | AUC-01 تا AUC-11 | DRAFT |
| `10-cross-app-contracts.md` | عملیات مشترک و مالکیت داده | DRAFT |
| `11-pages-forms-routes.md` | موجودی منطقی صفحه/فرم؛ URL و مسیر قطعی هنوز باز | DRAFT |
| `12-validation-errors.md` | اعتبارسنجی، خطا و نتیجه عملیات | DRAFT |
| `13-test-data.md` | مجموعه داده نمونه و وضعیت‌های لازم | DRAFT |
| `14-acceptance-criteria.md` | ۲۵ سناریوی پذیرش و دروازه‌های اتمام | DRAFT |
| `15-implementation-roadmap.md` | ترتیب توسعه و مرز فازها | DRAFT |
| `16-agent-execution-rules.md` | پروتکل Agentic، مرز Monorepo و قالب تسک‌های آینده | DRAFT |

## سلسله‌مراتب منابع

- **مسیر مهندسی نرم‌افزار ۲ (`main` — [course-tracks.md](../governance/course-tracks.md)):** این پوشه (`docs/phase2/` به‌عنوان نام پوشه تاریخی) مشخصات کامل محصول (`PB01`–`PB16`، Sprints 1–4) را تحت معماری `ADR-001` (React SPA + Django `JsonResponse`) تعریف می‌کند. دستورالعمل ۴فازی درس **برنامه‌نویسی وب** (شامل Django Templates و تأیید ایمیل فاز ۴) منحصراً متعلق به شاخه مجزای **`phase-2-demo`** است و در روند مهندسی نرم‌افزار ۲ (`main`) مانع یا الزام نیست (`CON-02`، `CON-04` و `CON-05` حل‌شده با تفکیک شاخه).
- **مبنای دامنه:** `G09-T03.pdf`، بخش IEEE 830 (به‌ویژه ۲-۳، ۲-۹ تا ۲-۱۶) و Product Backlog بخش ۴-۲ و اسپرینت‌ها در ۴-۳؛ تعریف‌کننده رفتار هدف.
- **کد مبنای تاییدشده و وضعیت جاری:** کمیت تاریخی پایان فاز اول `71f4d3f` روی شاخه `main` (Django 6.1.2 + PostgreSQL 17.12، ۳۴ migration خط مبنا و ۴۷ تست پایه؛ در آن تاریخ در ریشه مخزن بود) که در `P2-02` (`PR #2` / `46df0c6`) با حفظ کامل ۳۴ مهاجرت پایه و ۴۷ تست به **`backend/`** (`backend/apps/`، `backend/config/`، `backend/manage.py`) منتقل شده است؛ پس از آن اسکلت `frontend/` در `P2-04` (`PR #10`) و پیاده‌سازی کامل Sprint 1 (`MCR-001` با مهاجرت‌های `accounts/0003` و `0004` در `PR #60`/`#62`، APIهای `OP-ACC-01..07`، صفحات React و آزمون‌های یکپارچه/E2E در `PR #59–#78`) روی `main` ادغام شدند (در مجموع ۳۶ migration در کد و ۸۴ تست بک‌اند).
- **مستندات موجود در پروژه:** `../adr/ADR-001-monorepo-react-django-architecture.md`، `../architecture.md`، `../data-model.md`، `../project-scope.md`، `../phase1-checklist.md` و `../processes/{direct-purchase,place-bid,finalize-auction}.md`.
- **تصمیم صریح مالک پروژه (`ADR-001`):** PostgreSQL پیش از پایان فاز اول (انجام‌شده)؛ معماری هدف Monorepo شامل `backend/` (Django Views + Django Forms + `JsonResponse` + Session Auth + CSRF؛ بدون DRF؛ حفظ Admin Templates) و `frontend/` (React + Vite + TypeScript + React Router + Tailwind CSS + shadcn/ui + React Hook Form + Native Fetch + Vitest + RTL + Playwright؛ بدون Next.js/Redux/Zustand/TanStack Query)؛ طراحی بصری با Figma و Figwright MCP؛ مدیریت کار در GitHub Issues/Projects با PRهای بازبینی‌شده به `main` (بدون شاخه پشته‌ای)؛ Agent Kit در ریشه؛ و توسعه فاز دوم به‌ترتیب `accounts`, `catalog`, `orders`, `auctions`.

هیچ متنی که در اسناد ذیل «پیشنهاد» یا «تصمیم باز» آمده، خودبه‌خود الزام مصوب نیست. در برخورد منابع: تعارض را ثبت کنید، تصمیم صریح مالک را درباره معماری و ترتیب توسعه اعمال کنید، ولی در سایر تعارض‌ها و تصمیم‌های باز **حدس نزنید**.

## قواعد خواندن وضعیت‌ها

- `REQUIRED`: صریحاً لازم طبق منبع یا تصمیم قطعی؛ قابل‌تغییر فقط با تصمیم مستند.
- `BASELINE`: واقعیت مشاهده‌شده در کد مبنا (`71f4d3f`)، نه تضمین کارکرد ویژگی‌های پیاده‌سازی‌نشده فاز دوم.
- `PROPOSED`: پیشنهاد آماده بررسی؛ قابل‌استفاده برای کدنویسی نیست.
- `OPEN`: نیازمند تصمیم؛ توسعه قسمت وابسته متوقف است.
- `OUT-OF-SCOPE`: خارج از محدوده تصویب‌شده.
- وضعیت سند `DRAFT / IN_REVIEW / APPROVED / BLOCKED` است. **تنها `APPROVED` اجازه ساخت تسک اجرایی وابسته را می‌دهد.**

## محدودیت راستی‌آزمایی

تحلیل دامنه این مجموعه بر اساس سورس پروژه، دو PDF ارسالی و تصمیم‌های مالک تدوین شده و سندهای دامنه فاز دوم همچنان در وضعیت `DRAFT` هستند (در Sprint 1 بخش `accounts` و صفحات احراز هویت `frontend/` در `PR #59–#78` پیاده‌سازی و ادغام شده‌اند، اما قابلیت‌ها و صفحات Sprint 2–4 در `catalog`، `orders` و `auctions` هنوز پیاده‌سازی نشده‌اند). انتقال فاز اول به **PostgreSQL 17.12** در تاریخ `2026-11-24` (کمیت `648b864`) انجام شده و روی مبنای کد و تست `8b1446a` در `2026-11-26` تأیید شده است (`71f4d3f` مستندات فاز اول را تثبیت کرد): در بررسی `71f4d3f` (و پس از انتقال به `backend/config/settings.py` در `P2-02` / `46df0c6`) پیکربندی به پایگاه `auction_marketplace_db` متصل است، هر ۳۴ migration خط مبنا و ۲۹ محدودیت دامنه اعمال شده‌اند، و مجموعه کامل ۴۷ تست پایه روی پایگاه مجزای `test_auction_marketplace_db` موفق بوده‌اند. در بررسی مستقیم `2026-11-26`، پایگاه مجزای `auction_marketplace_restore_check` با `34` رکورد `django_migrations`، `1` رکورد `accounts_user` و `29` محدودیت دامنه تأیید شد؛ شواهد تهیه نسخه پشتیبان custom-format (حدود ۵۱ کیلوبایت)، `pg_restore --list` و اجرای `pg_restore` با کد خروج `0` مربوط به گزارش ارائه‌شده پیشین بوده و در ممیزی `71f4d3f` بازاجرا نشده‌اند (جزئیات و وضعیت جاری پس از Sprint 1 با ۳۶ migration و `84` تست در `test_auction_marketplace_db` در [قرارداد پایگاه داده](05-database-contract.md) ثبت است). پس از هر تغییر واقعی در کد یا ساختار مخزن، وضعیت `BASELINE` باید دوباره بررسی شود.

## اصل عدم تکثیر حقیقت

- تصمیم معماری و فناوری‌ها: `../adr/ADR-001-monorepo-react-django-architecture.md`.
- ساختار واقعی مدل‌ها: `../data-model.md` همراه با سورس؛ قرارداد استفاده در `05`، نه نسخه دوم مستقل برای تولید Migration.
- فرایندها: سه سند `../processes/` مرجع مرحله‌بندی فرایند است؛ `02` قواعد را تجمیع می‌کند.
- قابلیت‌ها: شناسه‌ها فقط در `01` تعریف می‌شوند؛ فایل‌های هر اپ جزئیات را باز می‌کنند.
- مجوزها: `03`؛ خطاها: `12`؛ معیار پذیرش: `14`؛ تصمیم‌های حل‌نشده و تعارض‌ها: فقط `04`.

## نقشه مراحل

`فاز اول (PostgreSQL + 71f4d3f) [انجام‌شده] → P2-01..P2-05 (Monorepo backend/, .github/, frontend/, .agents/) [ادغام‌شده در main] → Stage 1 (قفل تصمیم‌های Sprint 1 و SSoT؛ PR #14 / 4a5d399) [تکمیل‌شده] → Stage 2 (هم‌ترازی مستندات، MCR-001، OpenAPI 3.1 Sprint 1؛ PR #15 / 6b72dc2) [تکمیل‌شده با یافته‌های غیرمسدودکننده] → Stage 3 (حاکمیت مدیریت پروژه و GitHub؛ G6) [تکمیل‌شده: PRهای #16/#17/#34، ثبت ۲۴/۲۴ Issue بسته و بسته‌شدن Milestone #1] → Stage 4 (G7) و Stage 5 (G8) [موکول‌شده به اسپرینت‌های بعد] → Stage 6 (بنیان MCR-001 در Sprint 1 با مهاجرت‌های accounts/0003 و 0004 تحویل و روی test DB راستی‌آزمایی شده؛ عبور کلی G9/G10 ادعا نمی‌شود) → Sprint 1 (`PB01`–`PB04`) [PR #59–#78 ادغام‌شده] → توسعه عمودی `catalog → orders → auctions` طبق گیت‌های هر Sprint`

> **نکته:** تکمیل هم‌ترازی معماری در `P2-01` (`P2-01A/B/C`) به‌معنای `APPROVED` شدن خودکار قراردادهای فنی، شروع مهاجرت Monorepo یا بسته شدن تصمیم‌های `OPEN` نیست. قسمت‌های تعریف‌نشده همچنان با `OPEN` مشخص شده‌اند تا مدل یا توسعه‌دهنده جای آن‌ها را با فرضیات پر نکند.
