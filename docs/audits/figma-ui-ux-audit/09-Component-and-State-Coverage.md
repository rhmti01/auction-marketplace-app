# Component Evaluation & State Coverage Matrix

## Component Evaluation Matrix (6 Sets + 13 Standalone Components)

| Component ID | Component Name | Arch | Variants | States | Auto Layout | Tokens | A11y | RTL | Reuse | Overall | Findings |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `25:181` | Atom / Button | 3.5 | 2.0 | 1.5 | 4.5 | 3.5 | 3.0 | 4.0 | 1.0 | **2.88** | F-004, F-016, F-020 |
| `25:197` | Atom / AuctionStatusBadge | 4.5 | 5.0 | 4.5 | 4.5 | 4.0 | 4.0 | 4.0 | 3.0 | **4.19** | F-014 |
| `27:11` | Atom / InputField | 3.0 | 2.0 | 2.5 | 4.0 | 3.5 | 3.5 | 4.0 | 1.0 | **2.94** | F-004, F-018, F-019 |
| `28:245` | Molecule / Alert | 4.0 | 4.0 | 3.5 | 4.5 | 3.5 | 4.0 | 4.0 | 1.0 | **3.56** | F-004 |
| `28:353` | Organism / ProductCard | 4.0 | 3.5 | 3.0 | 4.0 | 3.5 | 3.5 | 3.5 | 3.5 | **3.56** | F-005, F-006, F-034 |
| `66:1074` | Molecule / HeaderNavCapsule | 3.5 | 3.0 | 2.5 | 4.5 | 3.5 | 1.5 | 3.5 | 3.5 | **3.19** | F-008, F-017, F-026, F-034 |
| `30:545` | Brand / Logo Mark | 4.0 | 3.0 | 4.0 | 3.0 | 3.0 | 4.0 | 4.0 | 5.0 | **3.75** | F-024 |
| `21:221` | Icon / Search | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 4.0 | **3.38** | F-021 |
| `21:222` | Icon / Gavel | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 4.0 | **3.38** | F-021 |
| `21:223` | Icon / Tag | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 4.0 | **3.38** | F-021 |
| `21:224` | Icon / Lock | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 4.5 | **3.44** | F-021 |
| `21:225` | Icon / ShieldCheck | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 2.5 | **3.19** | F-021 |
| `21:226` | Icon / Upload | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 3.5 | **3.31** | F-021 |
| `21:227` | Icon / MoreVertical | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 2.5 | **3.19** | F-021 |
| `21:228` | Icon / ChevronLeft-RTL | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.5 | 2.5 | **3.25** | F-021, F-039 |
| `28:174` | Icon / User | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 1.0 | **3.0** | F-020, F-021 |
| `28:175` | Icon / Plus | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 1.0 | **3.0** | F-020, F-021, F-039 |
| `28:176` | Icon / CheckCircle | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 2.0 | **3.12** | F-021 |
| `28:177` | Icon / AlertCircle | 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 4.0 | 4.0 | 2.5 | **3.19** | F-021 |

## Workflow & Screen State Completeness Matrix

| Screen / Component | Default | Empty | Loading | Success | Validation / Error | Disabled / Locked | Role / Auth States | Finding |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Atom / Button` | Present | N/A | Present (mislabeled) | N/A | N/A | Cobalt only | N/A | `F-016` |
| `Atom / InputField` | Present | N/A | N/A | Missing | Present | Present (Locked) | N/A | `F-018`, `F-019` |
| `ROOT-P01` | Present | N/A | Missing | N/A | N/A | N/A | Guest only | `F-025`, `F-026` |
| `ACC-P01` (Register) | Present | N/A | Missing | Missing | Missing | N/A | Guest | `F-027`, `F-029` |
| `ACC-P02` (Login) | **Missing** | N/A | Missing | Desktop only | Mobile only | N/A | Guest / Expired missing | `F-028`, `F-029` |
| `ACC-P03/04/05` (Profile) | Present | N/A | Missing | Missing | Missing | Present (low contrast) | Mobile pwd missing | `F-002`, `F-009` |
| `CAT-P01` (Catalog) | Present | Present | Missing | N/A | Missing (network) | N/A | Guest header leak | `F-013`, `F-026` |
| `CAT-P02` (Detail) | Present | N/A | Missing | N/A | Missing | Text-only strip | Text-only strip | `F-014`, `F-030` |
| `CAT-P05` (My Products) | Present | Present | Missing | N/A | Missing | Present (low contrast) | Owner | `F-009`, `F-033` |
| `CAT-P03` (Create) | Auction only | N/A | Missing | Missing | Sample box | N/A | Direct mode missing | `F-001`, `F-031` |
| `CAT-P04` (Edit) | Locked only | N/A | Missing | Missing | Conflict box | Present | Unlocked text-only | `F-032` |

## Follow-up component width experiment

The 13 standalone components and all 27 variants in the six existing sets were tested on temporary clones. Each clone was requested at 75% and 125% of its original width while preserving its original height. Each result was exported to SVG and the 80 SVGs were visually reviewed using local contact sheets. The 19 temporary source clones were removed after evidence was saved. These ratios are exploratory stress cases, not approved minimum or maximum component sizes. Some Figma sizing modes can change the returned height, so the recorded geometry is authoritative for each test.

- **Buttons (`25:181`):** At 75%, the `AuctionGold / Default` variant (`25:173`) has a label beyond the component's bounds. The SVG export cuts the overflowing text at its view box; Figma reported `clipsContent=false`, so this does not establish that the canvas clips it. The other button captures show reduced label clearance; no required minimum width was established.
- **Auction status badges (`25:197`):** At 75%, `ENDED_PENDING` (`25:187`) has text beyond the component bounds. SVG export cuts it; the clone reported `clipsContent=false`. Other badge labels become tightly fitted. Their approved minimum width is not documented by this experiment.
- **Header navigation (`66:1074`):** All four variants (`63:1041`, `64:1052`, `64:1063`, `68:1108`) have children beyond their bounds at 75%. The SVG export cuts the outer navigation labels; `clipsContent=false` means the export alone cannot establish canvas clipping. A narrow-layout/navigation behavior needs an explicit design.
- **Input fields (`27:11`), alerts (`28:245`) and product cards (`28:353`):** Both requested widths were visually sampled for every existing variant. Text wraps and occupies more height in some narrower examples. No independent conclusion about screen-reader behavior, interaction, or long dynamic input follows from these static examples.
- **Standalone icons and logo (`21:221`–`21:228`, `28:174`–`28:177`, `30:545`):** Changing only width distorts their aspect ratios in the rendered export. This is the expected consequence of the deliberately non-proportional resize and is not by itself a product defect. Use proportional sizing where the design requires an undistorted mark.

The `75%` and `125%` figures are width stress tests, not device viewport widths. SVG export can crop to the node's view box even when a Figma node itself does not clip children. Test intended minimum sizes and component use in real page layouts before treating any overflow as a user-facing defect.
