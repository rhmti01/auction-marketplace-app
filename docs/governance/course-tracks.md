# Course Track Separation Policy (`main` vs. `phase-2-demo`)

- **Status:** APPROVED (`2026-12-18`, Project Lead `rhmti01`)
- **Authoritative Summary:** This repository supports **two strictly separated university course tracks** on separate Git branches. Neither track's terminology, delivery model, or UI stack governs or blocks the other.

---

## 1. Track Comparison Matrix

| Dimension | Track A — Software Engineering 2 (**`main`**) | Track B — Web Programming / Web Engineering (**`phase-2-demo`**) |
|---|---|---|
| **Git Branches** | `main` and all SE2 feature/docs/ci/chore branches (`feat/*`, `docs/*`, `ci/*`, `chore/*`) | `phase-2-demo` *(isolated branch; never merged into `main` or vice versa)* |
| **Course Deliverable** | Software Engineering 2 (`تمرین T03` — IEEE 830 SRS, UML, Scrum) | Web Programming (`پروژه ۴فازی درس برنامه‌نویسی وب`) |
| **Methodology & Vocabulary** | **Scrum:** `Product Backlog` (`PB01`–`PB16`), `Sprint 1`–`Sprint 4`, Story Points, DoR/DoD, GitHub Issues & Milestones | **4 Course Phases (`فاز ۱` تا `فاز ۴`):** Phase 1 (Design), Phase 2 (Web Features), Phase 3 (Managers/Cookies/Sessions/Logs), Phase 4 (Email Verification/Testing/Optimization) |
| **Prohibited Cross-Track Terms** | Do **not** treat Web Programming "Phases 1–4", user-facing `Django Templates`, or Phase 4 email verification as SE2 requirements or blockers on `main`. | Do **not** use SE2 Scrum terms (`Product Backlog`, `PB*`, `Sprint`, `Scrum Master`) in Web Programming deliverables or docs on `phase-2-demo`. |
| **UI & API Architecture** | `ADR-001` Monorepo: **`frontend/` React SPA** (Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch) + **`backend/` Django Views/Forms/`JsonResponse`** + PostgreSQL 17 (`DjangoTemplates` retained only for `/admin/`). | **Pure Django** with server-rendered **Django Templates** (no React `frontend/` SPA). |
| **Primary Documentation** | `README.md`, `docs/adr/ADR-001-*.md`, `docs/governance/`, `docs/phase2/` *(historical directory name for SE2 Layer 1/2 specs)*, `docs/project-management/`, `docs/contracts/openapi.yaml` | Documentation specific to the `phase-2-demo` branch lives strictly on `phase-2-demo` and is excluded from `main`'s SE2 workflow. |

---

## 2. Conflict Resolution Effect (`CON-02`, `CON-04`, `CON-05`)

1. **`CON-05` (React SPA vs. Django Templates) — RESOLVED BY TRACK SEPARATION:**
   - User-facing **React SPA** (`ADR-001`) is the sole approved UI for **Software Engineering 2 (`main`)**.
   - User-facing **Django Templates** belongs exclusively to **Web Programming (`phase-2-demo`)**.
   - `CON-05` no longer blocks any Sprint, Issue, or PR on `main`.
2. **`CON-04` (4 Sprints vs. 4 Course Phases) — RESOLVED BY TRACK SEPARATION:**
   - `Sprint 1`–`Sprint 4` (`PB01`–`PB16`) belong exclusively to **Software Engineering 2 (`main`)**.
   - `فاز ۱` تا `فاز ۴` belong exclusively to **Web Programming (`phase-2-demo`)**.
3. **`CON-02` (Email Verification) — TRACK-SCOPED:**
   - Email verification is a **Web Programming Phase 4** requirement on `phase-2-demo` and is **out of scope** for SE2 `PB01`–`PB16` on `main` (unless explicitly added as a new SE2 backlog item/decision in the future).

---

## 3. Historical Directory & Identifier Preservation Rule

- Existing repository identifiers such as the directory path `docs/phase2/`, historical commit/PR prefixes (`P2-*`), and acceptance gate ID `GATE-PHASE2` are preserved **strictly as stable technical identifiers** so existing links, tests, `validate_pm_dag.py`, and CI checks remain unbroken.
- On `main`, those identifiers refer solely to the **Software Engineering 2 (`PB01`–`PB16` / Sprints 1–4)** specification and delivery pipeline, never to Web Programming's 4-phase Django Template track.
