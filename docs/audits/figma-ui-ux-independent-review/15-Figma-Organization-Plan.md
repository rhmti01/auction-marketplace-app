# Figma product-page reorganization

## Execution record

The user reported that the named version `Before product page consolidation` opened in preview. On that basis the reorganization was performed. The earlier blocker notes below describe the state before execution, not the current layout.

- Page `27:2` was renamed `02 — Product Design | طراحی محصول`. Design System remains on `0:1`.
- Six original Sprint 2 sections (`69:1119`, `70:1130`, `70:1325`, `70:1490`, `70:1580`, `70:1669`) were moved from `27:3` to `27:2`, preserving their relative vertical positions and shifting them to x=4100 to avoid overlap. Existing Sprint 1 sections and the working prototype copies remain on the product page. Section names retain sprint and domain traceability.
- Before removal, `27:3`, `27:4`, and `27:5` returned no child nodes; prototype scans of these pages returned no flows or connections. The three empty pages were removed after migration. Links referencing those old page IDs may require updating; existing design node IDs and the original Sprint 1 page ID remain.
- A before/after comparison of the two source-page trees covered 1,835 returned nodes. No IDs were missing, and no differences were found in the compared node type, child IDs, main-component ID, or bound-variable data. This comparison does not prove every Figma property or external reference is unchanged.
- The final product-page prototype scan covered 2,093 nodes without truncation: all 11 original starting points and all 9 reaction-bearing nodes were present, with no unresolved destinations. Automated flow traces followed mobile landing to login/registration, catalog to both product detail types, and seller inventory to the linked edit screen. Interactive presentation-mode clicking was not tested.
- Post-move Figma exports of the desktop catalog (`70:1131`) and mobile landing prototype (`156:2059`) displayed their content; this was a sample visual check, not an exhaustive screenshot comparison.
- The user's screenshot shows the version-history entry and their message reports successful preview; restoration and post-change cloud synchronization were not independently tested.

## Approved direction and current blocker

The user approved one current product-design page, organized by domain, alongside the separate design-system page. Sprint labels remain traceability information; cumulative copies by sprint are not the target. This is a structure decision, not approval of deferred product functionality or open business decisions.

At inspection, Figma Desktop stated: “This document contains unsaved changes. These changes are saved locally and will sync when Figma reconnects.” The bridge reported a connected local WebSocket, which does not establish server synchronization. A reliable named pre-move version and complete inventory of sprint 3 and 4 could not be verified. No page, node, or interaction was changed for this reorganization. Do not delete, move, or treat sprint 3/4 pages as empty on this evidence.

## Pre-move inventory: top-level nodes

| Source page | Node ID | Existing content |
| --- | --- | --- |
| Sprint 1 | 31:551 | Sprint 1 cover |
| Sprint 1 | 45:716 | Home / ROOT-P01 |
| Sprint 1 | 32:636 | Registration / ACC-P01 |
| Sprint 1 | 49:829 | Login / ACC-P02 |
| Sprint 1 | 50:873 | Profile, password change, logout / ACC-P03–05 |
| Sprint 1 | 51:968 | 404 |
| Sprint 1 | 156:1978 | Mobile login prototype frame |
| Sprint 1 | 156:2027 | Mobile registration prototype copy |
| Sprint 1 | 156:2059 | Mobile home prototype copy |
| Sprint 1 | 156:2093 | Mobile session-expired prototype frame |
| Sprint 2 | 69:1119 | Sprint 2 cover |
| Sprint 2 | 70:1130 | Catalog, search, filters / CAT-P01, P07 |
| Sprint 2 | 70:1325 | Product details and role states / CAT-P02 |
| Sprint 2 | 70:1490 | Seller inventory / CAT-P05 |
| Sprint 2 | 70:1580 | Product creation / CAT-P03 |
| Sprint 2 | 70:1669 | Product editing / CAT-P04 |

The design system is on page `0:1`; sprint 1 is page `27:2`, sprint 2 `27:3`, sprint 3 `27:4`, and sprint 4 `27:5`. Sprint 3 and 4 content was not established: prior page reads timed out while Figma had a connection issue.

Follow-up after the reported connection restoration: the local bridge successfully returned pages `27:4` and `27:5`, each with an empty `children` array. This describes the current local document as returned by the bridge, not independently verified synchronized server content. Figma Desktop still displayed both the unsaved-changes warning and the warning that some changes would not sync until reconnection. No verified server-side backup or named version was established, so reorganization remains unexecuted.

## Prototype baseline

Sprint 1 scan: 648 nodes, not truncated; four starting points (`156:2059`, `156:2027`, `156:1978`, `156:2093`) and six reaction-bearing nodes: `156:1995` → `156:2027`, `156:2056` → `156:1978`, `174:5244` → `156:1978`, `174:5247` → `156:2027`, `174:5250` → `156:1978`, `156:2110` → `156:2027`.

Sprint 2 scan: 1,446 nodes, not truncated; seven starting points (`70:1131`, `70:1491`, `70:1581`, `70:1326`, `70:1400`, `70:1670`, `170:2528`), including two called “Edit product — desktop”. Three reaction-bearing nodes: `I70:1187;28:314` → `70:1400`, `I70:1203;28:334` → `70:1326`, `174:5412` → `70:1670`. Preserve both similarly named starting points pending verification; do not silently deduplicate them.

## Execution and verification after synchronization

1. Confirm Figma has synced, capture a named version, and inspect all four sprint pages including hidden nodes and prototype connections. Reconcile this baseline with any intervening changes.
2. Organize a single product page by domain: home and shared states; account; catalog and product details; seller inventory and forms. Reserve future domains without inventing features. Preserve existing source material and sprint traceability.
3. Before moving nodes, confirm the operation preserves or can restore node references, component bindings, and cross-frame interactions. Do not assume a move across pages preserves prototype wiring or flow starting points. Account for the existing prototype copies, which are currently part of the working flow.
4. Compare pre/post node IDs, screenshots, components, flow starting points and every recorded connection; test representative prototype paths. Preserve existing original pages until their contents, references and flows have been verified in the target. Any removal requires separate assessment of the complete inventory.
5. Record what was actually changed and verified; investigate any mismatch before further migration. Use the named version as recovery only after checking its availability.
