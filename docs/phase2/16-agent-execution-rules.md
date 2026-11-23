# 16 — پروتکل ایمن و قابل‌ردیابی توسعه Agentic AI

**وضعیت:** DRAFT | **این سند فعلاً برای تنظیم پروتکل است و مجوز کدنویسی نمی‌دهد.**

## ۱. نقش Agent

در مرحله تحلیل: خواندن منابع و گزارش اختلاف؛ در مرحله طراحی: پیشنهاد قراردادهای قابل‌تأیید؛ در مرحله اجرا: فقط وظیفه **مصوب و محدود**. Agent حق تبدیل حدس به تصمیم قطعی، تولید اپلیکیشن جدید یا تغییر پایگاه داده خودسرانه ندارد.

## ۲. توالی اجباری پیش از هر تسک

1. `docs/phase2/README.md`, `00-master-spec.md` و `01-feature-inventory.md` را بخوان.
2. Feature ID، BR ID، owner app، FR/PB و AC را پیدا کن.
3. `04-open-decisions.md` را برای تصمیم‌های موثر بررسی کن؛ اگر OPEN است `BLOCKED_BY_DECISION` اعلام و کد را تغییر نده.
4. گیت قبلی در `15` باید PASS باشد.
5. فقط اسناد مرتبط با همان app و `10/11/12/13/14` را بخوان.
6. با سورس واقعی فعلی بررسی کن فرض Baseline هنوز برقرار است؛ اگر ناسازگار شد گزارش بده.
7. فقط پس از approval سند طراحی فنی و تسک از سوی مالک پروژه، محدوده و فایل‌های مجاز قفل شوند.

## ۳. قالب استاندارد تسک اجرایی آینده

```yaml
Task-ID: P2-<APP>-<NNN>
Title: <عنوان دقیق>
Phase: 2
Feature-IDs: [ACC-01]
Requirement-IDs: [PB01, FR-01]
Business-Rules: [BR-01]
Owner-App: accounts
Dependencies: [GATE-0]
Documentation-Status: APPROVED
Allowed-Files: []             # قبل از اجرا باید دقیق پر شود
Forbidden-Files: []           # قبل از اجرا باید دقیق پر شود
Inputs: []                   # فیلدها، شکل داده و منبع معتبر
Outputs: []                  # نتیجه UI/DB/Contract
Preconditions: []
Postconditions: []
Error-Cases: []
Security-Constraints: []
Database-Impact: NONE         # یا درخواست تغییر مدل تأییدشده
Cross-App-Impact: []
Acceptance-Criteria: [AC-01]
Verification-Commands: []    # فقط فرمان‌های امن و مجاز
Rollback-Plan: <شرح>
Documentation-To-Update: []
Decision-References: []
Owner-Approval: REQUIRED
```

این یک **قالب** است، نه تسک قابل‌اجرا؛ همه فیلدهای `[]` و placeholderها باید پیش از شروع تکمیل شوند.

## ۴. محدوده تغییر و حفاظت از Baseline

- تا پایان فاز۱، تغییر مدل یا Migration به‌جز انتقال تاییدشده PostgreSQL ممنوع.
- پس از تثبیت Baseline، هر schema change نیازمند درخواست رسمی (`Model Change Request`) و تأیید است.
- تغییر `settings.py`, `config/urls.py`, مدل‌ها، Migrationها یا `docs/processes/` از طریق یک تسک feature معمولی مجاز نیست مگر در `Allowed-Files` صریحاً تصویب شده باشد.
- Agent مرحله `accounts` حق دست‌کاری logic `orders`/`auctions` را ندارد؛ درخواست تغییر cross-app به integration task ارجاع شود.
- هیچ Agent حق حذف سوابق، reset DB، fake migration یا حذف constraints برای رفع خطا را بدون تصمیم صریح ندارد.
- اطلاعات رمز و secret نباید در پاسخ، Log عمومی، commit یا فایل نمونه وارد شود.
- عملیات HTTP GET نباید سفارش یا Bid جدید ایجاد کند.

## ۵. اصل یک منبع حقیقت

| موضوع | مرجع اصلی |
|---|---|
| فازهای استاد | PDF استاد |
| نیازمندی عملکردی | IEEE 830 + `00/01` و تصمیمات مصوب |
| مدل موجود | سورس واقعی `models.py` و `../data-model.md` |
| فرآیند خرید/مزایده | `../processes` و BRهای `02` |
| تصمیم‌های اختلافی | `04-open-decisions.md` |
| مجوزها | `03-roles-permissions.md` |
| مرز cross-app | `10-cross-app-contracts.md` |
| نام URL/Template بعد از طراحی | نسخه `APPROVED` آینده از `11` |
| معیار پذیرش | `14-acceptance-criteria.md` |

در صورت تناقض باید **منبع، متن دو ادعا و اثر تصمیم** گزارش شود؛ هرگز یکی را در سکوت نادیده نگیر.

## ۶. روال Agent برای یک تسک (وقتی اجرا مجاز شد)

**Read → Scope → Decision Check → Design Check → Minimal Change → Review Diff → Verify → Update Documentation → Report**.

- قبل از edit یک فهرست دقیق فایل‌های در معرض تغییر ارائه کن.
- حداقل تغییر لازم؛ از refactor نامرتبط و تغییر رفتار بدون نیاز دوری کن.
- قبل از اجرای فرمان‌های DB، ماهیت خواندنی یا نوشتنی بودن را بررسی کن؛ اجرای migration/reset/seed روی دیتای ناآشنا بدون approval ممنوع.
- پس از edit diff را بر اساس قرارداد داده و مجوز مرور کن.
- آزمون/بررسی واقعی را گزارش کن؛ هرگز بدون اجرا ادعای PASS نکن.
- با شکست، علت را دسته‌بندی کن؛ workaround مخفی نده.

## ۷. شرایط توقف خودکار

`BLOCKED_BY_DECISION` برای DEC باز؛ `BLOCKED_BY_DEPENDENCY` برای Gate قبلی ناتمام؛ `BASELINE_MISMATCH` برای تفاوت سورس با مدل مستند؛ `SCOPE_VIOLATION` برای نیاز به فایل ممنوع؛ `UNVERIFIED_RESULT` برای ناتوانی در اجرای تست؛ `DATA_RISK` برای احتمال حذف/تغییر داده واقعی. با هرکدام **قبل از نوشتن تغییر خطرناک** متوقف و شواهد را ارائه کن.

## ۸. مرز اجرا برای هر app

| مرحله | فقط مسئولیت این مرحله | نیازمند قرارداد جدا |
|---|---|---|
| accounts | User/forms/auth/profile | تغییر Permission سراسری یا schema |
| catalog | Product/Category/UI | ساخت Auction در عملیات ترکیبی و بدون کد تکراری |
| orders | خرید مستقیم/Order و نمایش | قرارداد Order(AUCTION) برای Finalize |
| auctions | Bid/Finalize/Scheduler | تعامل اتمیک با Order و Product |

## ۹. الزامات گزارش پایان تسک

- Task ID و commit/diff مرتبط.
- فایل‌های تغییرکرده و علت تغییر.
- FR/PB/BR/AC تحت پوشش.
- تصمیم‌های مصوب استفاده‌شده.
- بررسی runtime/test اجراشده با نتیجه واقعی و محیط/DB مربوط.
- اثرات جانبی/ریسک/محدودیت‌ها.
- اسناد به‌روزرسانی‌شده.
- وضعیت نهایی: `PASS / PARTIAL / BLOCKED / FAILED` و گیت بعدی.

## ۱۰. ممنوعیت‌های صریح

- افزودن Payment/Wallet/Shipment/React API به دامنه آموزشی بدون تصمیم.
- ساخت UserRoleهای جداگانه buyer/seller بدون مصوبه.
- نگهداری highest_bid تکراری در مدل به بهانه سرعت بدون تحلیل مصوب.
- تبدیل `is_available=False` به «فروخته شد» بدون بررسی Order/Finalize.
- پذیرش Bid از seller یا خارج از زمان.
- ثبت چند Order برای یک Product.
- ذخیره قیمت سفارش از payload مرورگر.
- اجرای کار پس‌زمینه ناموجود را به‌عنوان انجام‌شده گزارش‌کردن.
- تفسیر `DRAFT` یا `PROPOSED` به‌عنوان دستور پیاده‌سازی.

## ۱۱. نقطه آغاز پس از ساخت این ZIP

این بسته را در ریشه مخزن طوری استخراج کنید که `docs/phase2/README.md` موجود شود. **فعلاً فقط اسناد را مرور، تصمیم‌های باز را نهایی و فاز۱ PostgreSQL را ببندید.** بعد از آن لایه فنی برای `accounts` نوشته، بررسی و APPROVED می‌شود؛ سپس تسک‌های محدوده‌دار ایجاد می‌شوند. بدون این مراحل هیچ Agent نباید وارد تغییر فاز دوم شود.
