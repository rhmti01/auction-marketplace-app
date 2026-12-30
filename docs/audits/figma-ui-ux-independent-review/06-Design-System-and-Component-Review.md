# Design system and component review

Button set 25:181 returned 34 component children including default, disabled, hover, focus and loading examples. Completeness for every variant, active state and actual interaction is unassessed. 165:2235 is a Password/Default component. Profile 51:934 includes input, button and alert instances; catalog 70:1270 includes button 174:5400. These instances demonstrate real component linkage in sampled nodes; they do not establish whole-file adoption. F-004, F-016 and F-019 cannot be used unchanged.

Profile 51:939 uses bound spacing and 51:941 a text style. The samples refute absolute zero claims, but do not establish a new percentage or comprehensive token compliance. Colors, dark mode, typography, grids, radii, shadows, icons, product cards, status badges, component properties and all variant combinations were not comprehensively inspected. Do not mandate a particular token architecture solely because a collection differs from the prior agent's preference. Audit bound values, semantic roles, visual output and actual reuse against a stable version.
Evidence is a point-in-time read of the connected Figma document; no historic snapshot or change history was available. Node IDs are local references, not proof of runtime behavior. See [limitations](13-Evidence-and-Coverage-Limitations.md).

## Retry additions

The Color collection still has one mode and 28 variables, while Color / Dark is a separate one-mode collection with 17 variables. Names differ (e.g. direct/solid vs direct/fg); a single-mode architecture is a design choice, and conformance or runtime theme behavior was not verified. Local styles now number 61 text and two effect styles, with zero paint/grid styles. HeaderNavCapsule set 66:1074 contains MyAuctions, MyOrders and guest variants; earlier statements that these variants do not exist are stale. Catalog desktop/mobile card instances reference shared components 28:300 and 28:316, with nested auction badge 25:189.

## Further targeted checks

Dark preview strip 28:211 and descendants bind dark collection variables including bg/canvas, bg/surface, border and text. Pagination middle state 170:2649 is a Figma component that contains previous 170:2648, numbered pages and next 28:264. Its full variant set and actual interactions remain unverified. Former helper 25:205 now reads generic supporting text. Radius names still include pixel literals. Selected logo instances 32:689, 50:859, 51:938 and 70:1276 report 32×32 bounds.
