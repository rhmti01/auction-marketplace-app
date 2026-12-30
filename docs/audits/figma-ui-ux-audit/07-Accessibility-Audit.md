# Accessibility Audit (WCAG 2.2 Level AA Reference)

> Static Figma inspection cannot prove full WCAG compliance. Implementation-dependent criteria (semantic HTML, ARIA roles, screen-reader announcements, real keyboard focus order) are marked **Requires Implementation Verification**.

## Verified Contrast Failures (Exact RGB Luminance Math)

| Node / Location | Foreground | Background | Ratio | Threshold | Status | Finding |
| --- | --- | --- | ---: | ---: | --- | --- |
| Dark Direct DEFAULT (`28:106`) | `#FFFFFF` | `#10B981` | **2.54:1** | 4.5:1 | **FAIL** | `F-007` |
| Dark Danger DEFAULT (`28:120`) | `#FFFFFF` | `#EF4444` | **3.76:1** | 4.5:1 | **FAIL** | `F-007` |
| `HeaderNavCapsule` active pill vs bg | `#E8EFFA` | `#F9FAFB` | **1.11:1** | 3.0:1 (non-text) | **FAIL** | `F-008` |
| `ACC-P03` Desktop read-only email (`51:919`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| `ACC-P03` Desktop read-only phone (`51:925`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| `ACC-P03` Mobile read-only email (`51:950`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| `ACC-P03` Mobile read-only phone (`51:956`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| `CAT-P05` Desktop `قفل‌شده` badge (`70:1552`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| `CAT-P05` Mobile `قفل‌شده` badge (`73:1830`) | `#6B7280` | `#F3F4F6` | **4.39:1** | 4.5:1 | **FAIL** | `F-009` |
| Disabled Button (`25:180`) | `#6B7280` | `#F3F4F6` | 4.39:1 | Exempt (disabled) | Info | `F-016` |

## Additional Verified WCAG 2.2 AA Design Risks

- **SC 1.3.1 Info & Relationships:** Detached label/input on `CAT-P03 Mobile` (`F-001`).
- **SC 1.4.1 Use of Color:** `HeaderNavCapsule` explicitly forbids non-color active indicator (`F-008`).
- **SC 1.4.4 / Readability:** 142 text nodes use `10px–11px` Persian copy (`F-012`); mobile inputs at `12px` trigger iOS zoom (`F-011`).
- **SC 2.5.8 Target Size:** 79 interactive-named controls are 24–43px (below DS 44px rule); 2 metadata chip rows are 18px (`F-010`).
- **SC 3.3.8 Accessible Authentication:** Password fields omit Show/Hide toggles (`F-029`).
- **Requires Implementation Verification:** DOM tab order, ARIA `aria-current`, live-region error announcements, keyboard Escape dismissal, `200%` text scaling reflow.
