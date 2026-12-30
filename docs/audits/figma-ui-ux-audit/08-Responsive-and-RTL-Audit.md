# Responsive and Persian RTL Audit

## 1. Original Responsive Findings (1440px Desktop vs 390px Mobile)

- **Only 2 viewports designed:** `1440px` and `390px`. Intermediate widths (`320px`, `360px`, `430px`, `768px`, `1024px`, `1280px`) are **unverified** (dynamic resizing not executed to keep Figma strictly read-only).
- **Desktop (3.47/5.00) vs Mobile (2.97/5.00):** Mobile trails by **0.5 points**, driven by:
  - `F-001` (`CAT-P03 Mobile`): detached Base Price label/input.
  - `F-002` (`ACC-P03/04/05 Mobile`): missing 3 Change Password input fields.
  - `F-010`: mobile buttons/chips compressed to 28–40px.
  - `F-011`: mobile Sprint 2 inputs at 12px (iOS auto-zoom).
  - `F-012`: 14 Sprint 2 mobile text nodes at 10px.
  - `F-027`: mobile registration drops phone ASCII & password policy hints.
  - `F-025`: mobile landing hero has no catalog navigation path at all.
  - `F-038`: shortened mobile test email (`sara@example.com`) hides long-email overflow risk.

## 2. Persian RTL & Localization Audit

- **Positive:** 0% `letter-spacing` across all 11 Text Styles (preserves cursive Persian glyph joining); Yekan Bakh font family used uniformly; RTL Back button direction (`بازگشت ›`) is properly mirrored; key non-directional icons (`Search`, `Lock`, `Gavel`) are unmirrored.
- **Defects:**
  - `F-034`: **260 Persian TEXT nodes** carry `textAlignHorizontal='LEFT'`.
  - `F-035`: Mixed Persian/Latin digits in 4 S2 nodes and conflict between DS masked phone guide (Persian digits) vs S1 ASCII input (`09126897505`).
  - `F-039`: Raw Unicode `‹` used in breadcrumbs instead of `Icon / ChevronLeft-RTL`.
  - `F-014`: Unresolved Jalali date/time format placeholder (`قالب نهایی تاریخ در حال تعیین`).

## 3. Follow-up visual review of resized Figma frames

All 94 previously exported SVGs (22 baseline screens, 66 resized screen captures, and six Design System sections) were rendered into 24 local contact sheets and reviewed visually. The resized frames are exploratory Figma clones, using the original frame height as the requested height; Figma sometimes changed the resulting height. These are not screenshots of a running website and do not establish the application's actual breakpoints, scroll behavior, keyboard use, or responsive implementation.

The 16 prior immediate-child overflow candidates are reviewed below. An overflow can affect only blank padding or be intentional, so a coordinate flag alone is not a confirmed user-visible defect. "No clear loss" means no material content loss was clear in the contact-sheet rendering, not that every nested element passed inspection at full resolution.

| Original frame | Width | Visual assessment |
| --- | ---: | --- |
| `32:638` registration desktop | 768 | Blue side panel is outside the visible frame; registration remains visible. |
| `32:638` | 1024 | Blue side panel and its contents are visibly cut off. |
| `32:638` | 1280 | Text in the blue side panel is visibly cut off. |
| `45:718` landing desktop | 1024 | Bottom child extends beyond frame; no clear loss of essential content at contact-sheet scale. |
| `45:718` | 1280 | Bottom child extends beyond frame; no clear loss of essential content at contact-sheet scale. |
| `70:1131` catalog desktop | 1024 | Product grid is cut at the right edge; the fourth card is not fully visible. |
| `70:1326` auction detail desktop | 1024 | Product description runs beyond the lower clipped edge. |
| `70:1326` | 1280 | Bottom child extends beyond frame; no clear loss of essential content at contact-sheet scale. |
| `70:1382` auction detail mobile | 360 | Lower informational panel is cut at the bottom. |
| `70:1400` direct detail desktop | 1024 | Lower product description reaches the clipped bottom edge. |
| `70:1470` direct detail mobile | 360 | Lower informational panel is cut at the bottom. |
| `70:1470` | 430 | Lower child extends beyond frame; no clear loss of essential content at contact-sheet scale. |
| `70:1491` seller inventory desktop | 1024 | Lower empty-state section is clipped below the table. |
| `70:1581` create product desktop | 1024 | Bottom child extends beyond frame; primary form actions remain visible at contact-sheet scale. |
| `70:1654` create product mobile | 360 | Lower child extends beyond frame; form actions remain visible at contact-sheet scale. |
| `70:1654` | 430 | Lower child extends beyond frame; form actions remain visible at contact-sheet scale. |

Additional visible 768 px problems were not identified by the original immediate-child bounds check: `49:831` login has most of the form obscured/cut off, `50:875` profile compresses the account column to a narrow strip, and `70:1131`, `70:1326`, `70:1400`, `70:1491`, and `70:1581` compress or cut important catalog content. `45:718` and `70:1670` also show clipped header or constrained columns at 768 px. These observations motivate explicit tablet layouts in the design; they do not prove a defect in the separately implemented application.

Evidence is retained outside the repository as rendered contact sheets and the original SVG/geometry files. Review at contact-sheet scale does not establish text-level details or raster image fidelity. Separate browser and accessibility testing remains necessary for implemented pages.
