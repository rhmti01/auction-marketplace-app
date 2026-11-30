# Cross-Sprint Dependency Map & Capacity Risk Review

---

## 1. End-to-End Dependency Graph (Cross-Sprint DAG)

```mermaid
flowchart TD
    %% Sprint 1
    S1INF["S1-PB01-INFRA-01 (FE Scaffold - AR)"] --> S1FE1["S1-PB01-FE-01 (Register UI - AR)"]
    S1INF --> S1FE2["S1-PB02-FE-01 (Login/AuthContext - AR)"]
    S1INT1["S1-PB01-INT-01 (Global/Auth Contract - AR DRI)"] --> S1BE1["S1-PB01-BE-01 (Register API - Sana)"]
    S1INT1 --> S1FE1
    S1INT1 --> S1BE2["S1-PB02-BE-01 (Login/CSRF API - Sana)"]
    S1INT1 --> S1FE2
    S1INT1 --> S2BE5["S2-PB05-BE-01 (Categories Admin/API - Sana)"]
    S1INT1 --> S2INT6["S2-PB06-INT-01 (Catalog Contract - AR DRI)"]

    S1BE2 --> S1BE3["S1-PB03-BE-01 (Logout API - Sana)"]
    S1BE2 --> S1BE4["S1-PB04-BE-01 (Profile API - Sana)"]
    S1FE2 --> S1FE3["S1-PB03-FE-01 (Logout UI - AR)"]
    S1FE2 --> S1FE4["S1-PB04-FE-01 (Profile UI - AR)"]

    S1BE1 --> S1TST["S1-PB04-TEST-01 (Accounts Tests - TBD)"]
    S1BE2 --> S1TST
    S1BE3 --> S1TST
    S1BE4 --> S1TST

    S1FE1 --> S1INT2["S1-PB04-INT-02 (GATE-ACC E2E - AR DRI)"]
    S1FE2 --> S1INT2
    S1FE3 --> S1INT2
    S1FE4 --> S1INT2
    S1TST --> S1INT2

    %% Sprint 2
    S1INF --> S2FE8["S2-PB08-FE-01 (List/Search UI - AR)"]
    S1BE2 --> S2BE6["S2-PB06-BE-01 (Product Create API - Sana)"]
    S2BE5 --> S2BE6
    S2BE5 --> S2BE8["S2-PB08-BE-01 (List/Search API - Sana)"]
    S2INT6 --> S2BE6
    S2INT6 --> S2FE6["S2-PB06-FE-01 (Create UI - AR)"]
    S1FE2 --> S2FE6
    S2INT6 --> S2BE8
    S2INT6 --> S2FE8

    S2BE6 --> S2BE7["S2-PB07-BE-01 (My Products/Edit API - Sana)"]
    S2FE6 --> S2FE7["S2-PB07-FE-01 (My Products/Edit UI - AR)"]
    S2BE6 --> S2BE9["S2-PB09-BE-01 (Detail API - Sana)"]
    S2BE8 --> S2BE9
    S2FE8 --> S2FE9["S2-PB09-FE-01 (Detail UI - AR)"]

    S2BE5 --> S2TST["S2-PB09-TEST-01 (Catalog Tests - TBD)"]
    S2BE6 --> S2TST
    S2BE7 --> S2TST
    S2BE8 --> S2TST
    S2BE9 --> S2TST

    %% Sprint 3
    S2INT6 --> S3INT10["S3-PB10-INT-01 (Direct Order Contract - AR DRI)"]
    S2INT6 --> S3INT11["S3-PB11-INT-01 (Auction/Bid Contract - AR DRI)"]
    S2BE9 --> S3BE10["S3-PB10-BE-01 (Direct Purchase C2 - Sana)"]
    S3INT10 --> S3BE10
    S2FE9 --> S3FE10["S3-PB10-FE-01 (ORD-P01 UI - AR)"]
    S3INT10 --> S3FE10
    S3BE10 --> S3TST10["S3-PB10-TEST-01 (PG Purchase Tests - TBD)"]

    S2BE6 --> S3BE11["S3-PB11-BE-01 (Atomic C1 + State - Sana)"]
    S2BE9 --> S3BE11
    S3INT11 --> S3BE11
    S2FE6 --> S3FE11["S3-PB11-FE-01 (Auction Config + AUC-P01 - AR)"]
    S2FE7 --> S3FE11
    S2FE9 --> S3FE11
    S3INT11 --> S3FE11

    S3BE11 --> S3BE12["S3-PB12-BE-01 (Concurrent Bid C3 - Sana)"]
    S3FE11 --> S3FE12["S3-PB12-FE-01 (Bid Form AUC-P02 - AR)"]
    S3BE11 --> S3TST12["S3-PB12-TEST-01 (PG Bid Tests - TBD)"]
    S3BE12 --> S3TST12
    S3BE12 --> S3BE13["S3-PB13-BE-01 (Bid History API - Sana)"]
    S3FE12 --> S3FE13["S3-PB13-FE-01 (History + My Auctions - AR)"]

    %% Sprint 4
    S3INT10 --> S4INT14["S4-PB14-INT-01 (Finalize/Order Contract - AR DRI)"]
    S3INT11 --> S4INT14
    S3BE10 --> S4BE14["S4-PB14-BE-01 (ORD-07 + Finalize C4 - Sana)"]
    S3BE12 --> S4BE14
    S4INT14 --> S4BE14
    S4BE14 --> S4BE14B["S4-PB14-BE-02 (Scheduler AUC-10 - Sana)"]
    S4BE14 --> S4TST14["S4-PB14-TEST-01 (PG Finalize Tests - TBD)"]
    S4BE14B --> S4TST14

    S3BE10 --> S4BE15["S4-PB15-BE-01 (Orders/Outcomes API - Sana)"]
    S4BE14 --> S4BE15
    S3FE10 --> S4FE15["S4-PB15-FE-01 (Order History/Detail UI - AR)"]
    S3FE13 --> S4FE15
    S4INT14 --> S4FE15

    S4BE14 --> S4BE16A["S4-PB16-BE-01 (Admin Harden + AC-24 - Sana)"]
    S4BE15 --> S4BE16A
    S4BE14B --> S4BE16B["S4-PB16-BE-02 (SEED-01..15 - Sana)"]
    S4BE15 --> S4BE16B

    S1INT2 --> S4E2E["S4-PB16-TEST-01 (GATE-PHASE2 E2E - AR DRI)"]
    S2TST --> S4E2E
    S3TST10 --> S4E2E
    S3TST12 --> S4E2E
    S4TST14 --> S4E2E
    S4FE15 --> S4E2E
    S4BE16A --> S4E2E
    S4BE16B --> S4E2E
```

---

## 2. Critical Path & Prerequisite Architecture Chains

1. **Longest Critical Path (10 Steps, `35` Provisional Pts):**
   `S1-PB01-INT-01` → `S1-PB02-BE-01` → `S2-PB06-BE-01` → `S2-PB09-BE-01` → `S3-PB11-BE-01` → `S3-PB12-BE-01` → `S4-PB14-BE-01` → `S4-PB14-BE-02` → `S4-PB16-BE-02` → `S4-PB16-TEST-01`.
2. **Contract-First Parallelism Gates:** Each domain's `Integration` contract task (`S1-PB01-INT-01`, `S2-PB06-INT-01`, `S3-PB10-INT-01`, `S3-PB11-INT-01`, `S4-PB14-INT-01`) closes target `DEC-*` gates and updates [api-contract-register.md](api-contract-register.md) / OpenAPI 3.1 (`DEC-36` **`APPROVED`** -> [docs/contracts/openapi.yaml](../contracts/openapi.yaml)), unblocking completely parallel Frontend (React + mocks + RTL) and Backend (Django Forms/Views + PostgreSQL tests) work inside every Sprint.
3. **Database vs. API Readiness:** All 6 Django models and 34 PostgreSQL migrations are **already implemented**, and **Sana Salimi** is now confirmed as **Backend DRI** (`OQ-TEAM-01A`). Zero DB schema blocks exist unless a `Model Change Request` arises; instead, **HTTP contract decisions (`DEC-14, 28, 31, 32, 33`)**, **Accounts policy decisions (`DEC-01..04, 15, 21, 22`)**, **Sana's GitHub username verification (`OQ-TEAM-01B`)**, and **dedicated `Testing` ownership (`OQ-TEAM-01C`: 5 `Testing` tasks = `TBD`)** are the primary blockers.
4. **Cross-Sprint Structural Coupling (`OQ-PM-01`):** `PB06` (*Product Creation*) & `PB09` (*Product Details*) sit in Sprint 2, while `PB11` (*Auction Setup*, `C1` atomic `Product+Auction`) sits in Sprint 3. Sprint 2 implements `DIRECT` creation end-to-end and mounts clean Auction slots wired to live persistence in `S3-PB11-*`.

---

## 3. Capacity & Risk Reassessment (Single-DRI Model, Provisional Estimates)

> [!WARNING]
> **Provisional Estimates vs. Verified Velocity:** All Fibonacci estimates (`1, 2, 3, 5`) remain **provisional**. Verified velocity is **`0` (unmeasured)** until Sprint 1 completes. All four approved Sprint PB allocations remain untouched.

| Sprint | PBs | Total Pts (Prov.) | Abolfazl Rahmati *(Single DRI incl. Contracts/E2E)* | Sana Salimi *(Confirmed Backend DRI)* | `TBD` *(Dedicated Testing DRI — `OQ-TEAM-01C`)* | Capacity & Bottleneck Diagnosis (2 Devs × 2 Weeks) |
|---|---|---|---|---|---|---|
| **Sprint 1** | `PB01–04` | **30 pts** (12 tasks) | **19 pts** (7 tasks + Scrum Master/Lead PR review) | **8 pts** (4 Backend tasks) | **3 pts** (1 Testing task) | **FRONTEND & CONTRACT OVERLOAD + `DEC-*` GATE.** Abolfazl carries `19` pts (building missing `frontend/` `5` pts + closing 12 global/accounts `DEC-*` gates + 4 React pages + live auth E2E) alongside Scrum Master setup. Sana (`8` pts BE) is unblocked as soon as the 12 Sprint 1 `DEC-*` gates close; `3` Testing pts remain **`TBD`** pending `OQ-TEAM-01C`. |
| **Sprint 2** | `PB05–09` | **31 pts** (11 tasks) | **15 pts** (5 tasks) | **13 pts** (5 Backend tasks) | **3 pts** (1 Testing task) | **SYMMETRICALLY OVERLOADED (5 PBs).** Five full catalog PBs (`Category` API, `multipart` image upload, Edit locks, Search/Filter/Pagination, Detail) in 10 working days leave minimal buffer for `protect-main` PR reviews or Figma UI iteration (`15` pts FE/INT + `13` pts BE + `3` pts Catalog Testing). |
| **Sprint 3** | `PB10–13` | **39 pts** (12 tasks) | **15 pts** (6 tasks) | **16 pts** (4 Backend tasks) | **8 pts** (2 PG Concurrency Testing tasks) | **CRITICAL BACKEND & CONCURRENCY OVERLOAD.** Concentrating `C2` Direct Purchase (`5` pts), `C1` Atomic Product+Auction (`3` pts), `C3` Concurrent Bid (`5` pts), and Bid History (`3` pts) puts **`16` pts on Sana**, plus **`8` pts** of multi-threaded PostgreSQL `DB-G08` concurrency tests (`S3-PB10-TEST-01`, `S3-PB12-TEST-01` = **`24` backend-domain pts total** if Testing is also handled on Backend) in 2 weeks — the #1 schedule breakdown risk across all 8 weeks. |
| **Sprint 4** | `PB14–16` | **30 pts** (9 tasks) | **10 pts** (3 tasks) | **15 pts** (5 Backend tasks) | **5 pts** (1 PG Finalize Testing task) | **BACKEND-HEAVY CLOSEOUT CRUNCH.** Finalize `C4` + `ORD-07` (`5` pts), Periodic Scheduler (`2` pts), Order History/Detail APIs (`3` pts), Admin hardening (`2` pts), and `SEED-01..15` (`3` pts) load **`15` pts on Sana**, plus **`5` pts** of PG Bid-vs-Finalize race tests (`S4-PB14-TEST-01`) ahead of final Playwright `GATE-PHASE2` E2E (`S4-PB16-TEST-01`). |

### Key Critical Risks & Practical Mitigations *(Without Altering PB Sprint Allocation)*
1. **Resolve Batch 1 `DEC-*` + `OQ-TEAM-01B`/`01C` Before Sprint 1 Clock Starts:** Close the 12 Sprint 1 `DEC-*` gates in [sprint-01-decision-brief.md](sprint-01-decision-brief.md), verify Sana Salimi's GitHub username (`OQ-TEAM-01B`), and confirm who owns the 5 dedicated `Testing` tasks (`OQ-TEAM-01C`) **prior to Sprint 1 Day 1** so Abolfazl isn't resolving 12 policy decisions inside an already 19-pt Sprint 1 and mutual `protect-main` PR reviews run smoothly.
2. **Pull Integration Decisions Left by One Sprint:** Close Sprint 2 Catalog `DEC-*` during Sprint 1 Week 2; close Sprint 3 Purchase/Auction `DEC-*` during Sprint 2 Week 2; close Sprint 4 Settlement/Admin `DEC-*` during Sprint 3 Week 2.
3. **Protect Sprint 3 Backend Concurrency Bandwidth:** Keep `PB10` (`orders`) and `PB11` (`auctions`) independent early in Sprint 3, prioritize PostgreSQL `select_for_update()` core tests (`S3-PB10-TEST-01`, `S3-PB12-TEST-01`) mid-sprint rather than end-of-sprint, decide `OQ-TEAM-01C` Testing allocation realistically, and allow Abolfazl (whose FE load drops in Sprint 4) to support test fixtures/DTO mock parity reviews cleanly.
