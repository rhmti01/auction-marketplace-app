# Classical ISO 9241 Interaction Principles Evaluation

## Aggregate Metric Scores (S1 + S2, 22 Screens)

| Metric | Classical Principle | Average Score | Notes |
| --- | --- | ---: | --- |
| **M1** | Suitability for the Task | **3.18** | Mobile form blocker `F-001` & missing inputs `F-002` lower M1 significantly |
| **M2** | Self-descriptiveness | **3.5** | Good Persian copy overall; hurt by TBD date `F-014`, color-only nav `F-008`, tiny fonts `F-012` |
| **M3** | Controllability | **3.14** | Missing pagination `F-013`, limited mobile controls, no logout/edit undo specs |
| **M4** | Conformity with User Expectations | **3.23** | Strong RTL concept; hurt by 0% component adoption, 260 LEFT-aligned nodes, spec mismatch `F-018` |
| **M5** | Error Tolerance | **2.9** | Asymmetric login states `F-028`, missing mobile password rules `F-027`, missing network/server error frames |
| **M6** | Suitability for Individualization | **2.5** | N/A on most static forms; limited filtering on `CAT-P05`; unclarified Dark Mode toggle `F-042` |
| **M7** | Suitability for Learning | **3.48** | Clear 3-step onboarding; hurt by guest nav confusion `F-026` & missing Direct/Edit states |

## Screen-Level ISO Matrix

| Screen ID | Platform | M1 | M2 | M3 | M4 | M5 | M6 | M7 | Overall Score | Evidence Coverage | Findings Count |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ROOT-P01-D` | Desktop 1440px | 3.5 | 4.0 | 3.5 | 3.5 | N/A | N/A | 4.0 | **3.7** | 90% | 8 |
| `ROOT-P01-M` | Mobile 390px | 3.0 | 4.0 | 3.0 | 3.5 | N/A | N/A | 4.0 | **3.5** | 90% | 6 |
| `ACC-P01-D` | Desktop 1440px | 4.0 | 4.0 | 3.5 | 4.0 | 3.0 | N/A | 4.0 | **3.75** | 85% | 5 |
| `ACC-P01-M` | Mobile 390px | 3.5 | 3.0 | 3.5 | 3.5 | 2.5 | N/A | 3.0 | **3.17** | 85% | 7 |
| `ACC-P02-D` | Desktop 1440px | 4.0 | 4.0 | 3.5 | 3.5 | 2.5 | N/A | 3.5 | **3.5** | 80% | 5 |
| `ACC-P02-M` | Mobile 390px | 3.5 | 3.5 | 3.5 | 3.5 | 3.0 | N/A | 3.5 | **3.42** | 80% | 6 |
| `ACC-P03-D` | Desktop 1440px | 4.0 | 4.0 | 3.5 | 4.0 | 3.0 | 3.0 | 4.0 | **3.64** | 85% | 7 |
| `ACC-P03-M` | Mobile 390px | 1.5 | 2.5 | 2.0 | 2.0 | 2.0 | 2.5 | 2.5 | **2.14** | 85% | 8 |
| `ERR-404-D` | Desktop 1440px | 3.5 | 4.0 | 3.0 | 3.0 | 3.5 | N/A | 4.0 | **3.5** | 95% | 4 |
| `ERR-404-M` | Mobile 390px | 3.5 | 3.5 | 3.0 | 3.5 | 3.5 | N/A | 3.5 | **3.42** | 95% | 4 |
| `CAT-P01-D` | Desktop 1440px | 3.5 | 4.0 | 3.5 | 3.5 | 3.5 | 3.0 | 4.0 | **3.57** | 85% | 10 |
| `CAT-P01-M` | Mobile 390px | 3.0 | 3.5 | 3.5 | 3.0 | 3.0 | 2.5 | 3.5 | **3.14** | 85% | 8 |
| `CAT-P02A-D` | Desktop 1440px | 3.0 | 3.0 | 3.0 | 3.0 | 2.5 | N/A | 3.0 | **2.92** | 80% | 9 |
| `CAT-P02A-M` | Mobile 390px | 3.0 | 2.5 | 3.0 | 2.5 | 2.5 | N/A | 3.0 | **2.75** | 80% | 10 |
| `CAT-P02B-D` | Desktop 1440px | 3.5 | 3.5 | 3.0 | 3.5 | 2.5 | N/A | 3.5 | **3.25** | 80% | 10 |
| `CAT-P02B-M` | Mobile 390px | 3.0 | 3.5 | 3.0 | 3.0 | 2.5 | N/A | 3.5 | **3.08** | 80% | 10 |
| `CAT-P05-D` | Desktop 1440px | 3.5 | 4.0 | 3.0 | 3.5 | 3.0 | 2.0 | 4.0 | **3.29** | 85% | 9 |
| `CAT-P05-M` | Mobile 390px | 3.0 | 3.5 | 3.0 | 3.0 | 2.5 | 2.0 | 3.5 | **2.93** | 85% | 8 |
| `CAT-P03-D` | Desktop 1440px | 3.5 | 4.0 | 3.5 | 3.5 | 3.5 | N/A | 4.0 | **3.67** | 85% | 8 |
| `CAT-P03-M` | Mobile 390px | 1.5 | 2.0 | 2.5 | 2.0 | 2.0 | N/A | 2.0 | **2.0** | 85% | 9 |
| `CAT-P04-D` | Desktop 1440px | 3.0 | 3.5 | 3.0 | 3.5 | 4.0 | N/A | 3.5 | **3.42** | 85% | 7 |
| `CAT-P04-M` | Mobile 390px | 2.5 | 3.5 | 3.0 | 3.0 | 3.5 | N/A | 3.0 | **3.08** | 85% | 8 |

> **Weighting note:** Equal-weighted average across applicable, verifiable metrics (`N/A` excluded from denominator). Design System maturity (**2.58/5.00**) is intentionally kept separate.
