# Prioritized Remediation Backlog

| Backlog ID | Findings | Priority | Scope | Effort | Recommended Correction | Acceptance Criteria |
| --- | --- | --- | --- | --- | --- | --- |
| `BL-01` | `F-001` | **P0 — Blocker** | S2 `CAT-P03` Mobile | Small | Wrap each field in vertical Auto Layout; move `70:1665` below `73:1851`. | Label directly precedes input (≤8px gap). |
| `BL-02` | `F-002` | **P0 — Blocker** | S1 `ACC-P03` Mobile | Small | Add Current, New, Confirm password inputs + rules + error state. | Full password change parity with Desktop. |
| `BL-03` | `F-003`, `F-007`, `F-022` | **P1 — Critical DS** | DS Variables | Medium | Merge `Color / Dark` into `Color` Dark mode (28 tokens, aliased); fix `#10B981`/`#EF4444` contrast. | All Light/Dark pairs ≥4.5:1; 2 modes in `Color`. |
| `BL-04` | `F-008`, `F-009` | **P1 — A11y** | DS, S1, S2 | Small | Add non-color active indicator on `HeaderNavCapsule`; change 6 `#6B7280` nodes on `#F3F4F6` to `#4B5563`. | SC 1.4.1 & 1.4.3 pass verified. |
| `BL-05` | `F-004`, `F-016`, `F-019` | **P1 — DS Arch** | DS, S1, S2 | Large | Expand `Button` & `InputField` variants; replace raw frames in S1/S2 with DS instances. | ≥90% component adoption in S1/S2. |
| `BL-06` | `F-005`, `F-006`, `F-021` | **P1 — Tokens** | DS, S1, S2 | Large | Bind `textStyleId` (100%), `Spacing & Radius` tokens, and semantic strokes. | ≥90% token/style binding across 3 pages. |
| `BL-07` | `F-010`, `F-011`, `F-012` | **P1 — Mobile UX** | S1, S2 Mobile | Medium | Raise mobile inputs to 16px, functional text to ≥12px, controls to ≥44px. | Zero 10px text; zero 12px mobile inputs. |
| `BL-08` | `F-013`, `F-014`, `F-018` | **P1 — Specs** | DS, S2 | Small | Add Pagination (`F-023`), replace TBD date copy, add `AuctionStatusBadge`, fix `120`→`200` chars. | Zero TBD placeholders; specs match `07-catalog-spec.md`. |
| `BL-09` | `F-015` | **P1 — Handoff** | S1, S2 | Medium | Create clickable prototype flows + Dev Mode focus/breakpoint annotations. | Core S1 & S2 flows clickable & annotated. |
| `BL-10` | `F-017`, `F-020`, `F-024`, `F-039` | **P2 — Polish** | DS, S1, S2 | Medium | Add `MyAuctions`/`MyOrders` nav variants, fix logo ratio/min-height, swap Unicode glyphs to icons. | Zero stretched/undersized logos or raw glyphs. |
| `BL-11` | `F-025`–`F-033` | **P2 — States** | S1, S2 | Medium | Add Browse Catalog hero CTA, guest nav guard, Login Default, Direct Create, Unlocked Edit, CAT-P02 role mockups, CAT-P05 filters. | Complete state matrix coverage. |
| `BL-12` | `F-034`–`F-040` | **P3 — Hygiene** | DS, S1, S2 | Small | Fix 260 LEFT-aligned Persian texts, bidi digit doc, dup sentence `[73:1791]`, stale names, email parity, 404 header. | Clean RTL/layer hygiene across all pages. |
| `BL-13` | `F-041`, `F-042` | **P4 — Optional** | S1, DS | Small | Confirm landing footer and MVP Dark Mode toggle scope with Product Owner. | Decisions logged. |
