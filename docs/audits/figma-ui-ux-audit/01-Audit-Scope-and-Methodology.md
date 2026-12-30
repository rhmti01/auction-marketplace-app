# Audit Scope and Methodology

## 1. Strict Scope

- **In Scope:**
  - `0:1` — `01 — سیستم طراحی ۹ بخشی | Design System` (6 sections, 772 nodes)
  - `27:2` — `02 — Sprint 1 | احراز هویت و حساب کاربری` (6 sections, 352 nodes)
  - `27:3` — `03 — Sprint 2 | کاتالوگ و مدیریت کالا` (6 sections, 765 nodes)
- **Out of Scope (Not Audited):**
  - `27:4` — `04 — Sprint 3 | خرید مستقیم و مزایده زنده`
  - `27:5` — `05 — Sprint 4 | سفارش‌ها و نتایج نهایی`

## 2. MCP Tooling & Read-Only Evidence Strategy

- Verified connection via `ping`, `list_files`, `get_metadata`, `get_pages`.
- Extracted complete variable definitions via `get_variable_defs(documentation: true)` (4 collections, 78 variables).
- Extracted local styles via `get_styles(documentation: true)` (11 Text Styles, 2 Effect Styles, 0 Paint/Grid Styles).
- Extracted components & component sets per page via `get_local_components(documentation: true)`.
- Extracted full-fidelity recursive node trees for all 18 sections via `get_node(nodeId)` (1,889 total nodes).
- Checked prototype interactions via `get_reactions` on core components and Dev Mode notes via `get_annotations(measurements: true)` on all 3 pages.
- Captured reference screenshot `62-1037.png` for `HeaderNavCapsule`. (Full screenshot export timed out in Figma sandbox; noted transparently in `15-Audit-Coverage-and-Limitations.md`.)
- Cross-checked requirements read-only against `docs/phase2/07-catalog-spec.md`.

## 3. Evaluation Frameworks

1. **Primary:** Classical Seven ISO 9241 Interaction Principles (`M1` Suitability for the Task, `M2` Self-descriptiveness, `M3` Controllability, `M4` Conformity with User Expectations, `M5` Error Tolerance, `M6` Suitability for Individualization, `M7` Suitability for Learning). Scale: 1 (Very Poor) to 5 (Excellent); `N/A` and `NV` excluded from denominators.
2. **Secondary:** Design System (`DS-01`–`DS-07`), Visual Design Quality, WCAG 2.2 AA (color contrast RGB math, non-text contrast, target size SC 2.5.8, use of color SC 1.4.1), Persian RTL & Localization, Responsive Parity, and State Completeness.
3. **Aggregation:** Screen score = mean of applicable verifiable metrics (`M1`–`M7`). Sprint/Platform/Overall ISO score = unweighted mean of included screen scores. Design System score is reported **separately** and never blended into ISO screen scores.
