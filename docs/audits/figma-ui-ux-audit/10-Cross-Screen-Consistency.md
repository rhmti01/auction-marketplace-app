# Cross-Screen & Cross-Sprint Consistency Audit

| Pattern | Consistency Status | Evidence |
| --- | --- | --- |
| **Component Instantiation** | **Systemic Failure** | `Button`, `InputField`, `Alert` = 0 instances in S1 & S2 (`F-004`). |
| **Typography Styles** | **Systemic Failure** | 0/834 text nodes bind `textStyleId`; 64 unique combos (`F-005`). |
| **Spacing & Radius Tokens** | **Systemic Failure** | 10/10 variables unused; arbitrary paddings/radii everywhere (`F-006`). |
| **Touch Target Height** | **Inconsistent** | S1 mostly 40–44px; S2 drops to 28–42px (79 controls <44px, `F-010`). |
| **Mobile Input Font Size** | **Inconsistent** | S1 mobile inputs = 16px; S2 mobile inputs = 12px (`F-011`). |
| **Brand Logo Sizing** | **Inconsistent** | DS min 32px, 1:1; S1/S2 mobile shrink to 24–28px & stretch 0.91–0.93 (`F-024`). |
| **Sample User Data** | **Inconsistent** | Desktop `sara.mohammadi@example.com` vs Mobile `sara@example.com` (`F-038`). |
| **Iconography vs Unicode** | **Inconsistent** | DS provides Lucide SVGs; S2 injects raw `‹`, `▾`, `●`, `○`, `+` (`F-039`). |
| **Domain Color Coding** | **Consistent** | Green = Direct Sale (`#05603A`/`#D1F2DE`), Gold/Amber = Auction (`#FFC226`/`#FFF6DB`) held consistently across DS & S2. |
| **Persian Terminology** | **Mostly Consistent** | Consistent use of `قیمت ثابت` vs `قیمت پایه` and `بدون پرداخت آنلاین`. One spec mismatch (`120` vs `200` chars, `F-018`). |
