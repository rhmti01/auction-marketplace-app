# Sprint 2 Detailed Audit (`03 — Sprint 2`, Page `27:3`)

**Sprint 2 Overall ISO Score:** **3.09 / 5.00** across 12 concrete viewport frames (plus Role/Availability prose strip `70:1456`).
**Cover Section:** `69:1119` (`S2-00`) inspected — scope covers PB06–PB09 (`PB05` stays in Django `/admin/`).

### `CAT-P01-D` — Catalog /catalog (+ Empty Search) (Desktop 1440px)
- **Node:** `70:1131` | **Purpose:** Browse, search by title, filter by category
- **ISO Scores:** M1=3.5 | M2=4.0 | M3=3.5 | M4=3.5 | M5=3.5 | M6=3.0 | M7=4.0 → **Overall: 3.57/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-010`, `F-012`, `F-013`, `F-026`, `F-034`, `F-039`

### `CAT-P01-M` — Catalog /catalog (+ Empty Search) (Mobile 390px)
- **Node:** `70:1270` | **Purpose:** Mobile catalog browse, search & category filter
- **ISO Scores:** M1=3.0 | M2=3.5 | M3=3.5 | M4=3.0 | M5=3.0 | M6=2.5 | M7=3.5 → **Overall: 3.14/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-010`, `F-011`, `F-012`, `F-013`, `F-024`

### `CAT-P02A-D` — Product Detail — AUCTION (Desktop 1440px)
- **Node:** `70:1326` | **Purpose:** Inspect active auction product details & schedule
- **ISO Scores:** M1=3.0 | M2=3.0 | M3=3.0 | M4=3.0 | M5=2.5 | M6=N/A | M7=3.0 → **Overall: 2.92/5.00** (Evidence cov: 80%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-010`, `F-012`, `F-014`, `F-030`, `F-039`

### `CAT-P02A-M` — Product Detail — AUCTION (Mobile 390px)
- **Node:** `70:1382` | **Purpose:** Mobile auction product detail view
- **ISO Scores:** M1=3.0 | M2=2.5 | M3=3.0 | M4=2.5 | M5=2.5 | M6=N/A | M7=3.0 → **Overall: 2.75/5.00** (Evidence cov: 80%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-010`, `F-012`, `F-014`, `F-024`, `F-030`, `F-036`, `F-039`

### `CAT-P02B-D` — Product Detail — DIRECT (Desktop 1440px)
- **Node:** `70:1400` | **Purpose:** Inspect direct-sale fixed-price product
- **ISO Scores:** M1=3.5 | M2=3.5 | M3=3.0 | M4=3.5 | M5=2.5 | M6=N/A | M7=3.5 → **Overall: 3.25/5.00** (Evidence cov: 80%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-010`, `F-012`, `F-030`, `F-035`, `F-037`, `F-039`

### `CAT-P02B-M` — Product Detail — DIRECT (Mobile 390px)
- **Node:** `70:1470` | **Purpose:** Mobile direct-sale product detail view
- **ISO Scores:** M1=3.0 | M2=3.5 | M3=3.0 | M4=3.0 | M5=2.5 | M6=N/A | M7=3.5 → **Overall: 3.08/5.00** (Evidence cov: 80%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-010`, `F-012`, `F-024`, `F-030`, `F-035`, `F-037`, `F-039`

### `CAT-P05-D` — My Products (Seller Inventory) (Desktop 1440px)
- **Node:** `70:1491` | **Purpose:** List seller-owned products with edit lock states
- **ISO Scores:** M1=3.5 | M2=4.0 | M3=3.0 | M4=3.5 | M5=3.0 | M6=2.0 | M7=4.0 → **Overall: 3.29/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-009`, `F-010`, `F-012`, `F-033`, `F-039`

### `CAT-P05-M` — My Products (Seller Inventory) (Mobile 390px)
- **Node:** `70:1567` | **Purpose:** Mobile seller inventory cards
- **ISO Scores:** M1=3.0 | M2=3.5 | M3=3.0 | M4=3.0 | M5=2.5 | M6=2.0 | M7=3.5 → **Overall: 2.93/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-009`, `F-010`, `F-012`, `F-024`, `F-033`

### `CAT-P03-D` — Create Product (Auction Mode) (Desktop 1440px)
- **Node:** `70:1581` | **Purpose:** Create new product (direct or auction)
- **ISO Scores:** M1=3.5 | M2=4.0 | M3=3.5 | M4=3.5 | M5=3.5 | M6=N/A | M7=4.0 → **Overall: 3.67/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-010`, `F-012`, `F-031`, `F-039`

### `CAT-P03-M` — Create Product (Auction Mode) (Mobile 390px)
- **Node:** `70:1654` | **Purpose:** Mobile product creation form
- **ISO Scores:** M1=1.5 | M2=2.0 | M3=2.5 | M4=2.0 | M5=2.0 | M6=N/A | M7=2.0 → **Overall: 2.0/5.00** (Evidence cov: 85%)
- **Findings:** `F-001`, `F-004`, `F-005`, `F-006`, `F-010`, `F-011`, `F-012`, `F-024`, `F-031`

### `CAT-P04-D` — Edit Product (Locked State) (Desktop 1440px)
- **Node:** `70:1670` | **Purpose:** Edit allowed fields & display locked auction fields
- **ISO Scores:** M1=3.0 | M2=3.5 | M3=3.0 | M4=3.5 | M5=4.0 | M6=N/A | M7=3.5 → **Overall: 3.42/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-008`, `F-010`, `F-012`, `F-032`

### `CAT-P04-M` — Edit Product (Locked State) (Mobile 390px)
- **Node:** `70:1728` | **Purpose:** Mobile edit product form
- **ISO Scores:** M1=2.5 | M2=3.5 | M3=3.0 | M4=3.0 | M5=3.5 | M6=N/A | M7=3.0 → **Overall: 3.08/5.00** (Evidence cov: 85%)
- **Findings:** `F-004`, `F-005`, `F-006`, `F-010`, `F-011`, `F-012`, `F-024`, `F-032`


## Sprint 2 Critical Summary
- **Blocker `F-001` (S0):** `CAT-P03 Mobile` places `Mob Auction Dates Hint` (`70:1665`) between Base Price label (`73:1850`) and Base Price input (`73:1851`).
- **High:** `F-004`/`F-005`/`F-006` (DS adoption/styles/tokens), `F-009` (`قفل‌شده` badges `4.39:1`), `F-010` (touch targets <44px), `F-011` (mobile inputs at 12px → iOS auto-zoom), `F-012` (10–11px Persian copy), `F-013` (missing pagination), `F-014` (`قالب نهایی تاریخ در حال تعیین` TBD placeholder + missing `AuctionStatusBadge`).
- **Medium/Low:** `F-030` (text-only role/availability states), `F-031` (missing Direct Sale create state), `F-032` (missing editable desc/cat/image & unlocked edit state), `F-033` (seller inventory lacks search/filter/pagination), `F-036` (duplicate sentence `[73:1790]`/`[73:1791]`), `F-037` (stale 'Auction'/'Gold' names on DIRECT frames), `F-039` (raw Unicode glyphs).
