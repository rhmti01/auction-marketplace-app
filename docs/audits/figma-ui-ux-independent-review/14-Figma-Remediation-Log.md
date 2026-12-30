# Figma remediation log

Changes were made to the connected file `Auction Marketplace — Design System & Pages`. Historical audit observations remain snapshots. No project code or staged audit was modified.

## IR-007 — mobile default login

- Before: Sprint 1 default frame `156:1978`, body `156:1983`, contained visible invalid-credential alert instance `172:4735`.
- Change: set `172:4735.visible` to `false`; the alert was retained for reversibility.
- Read-back: the instance reports `visible=false`; auto-layout shrank the form body from 406px to 346px and repositioned its inputs. The separate error frame `50:855` retains its visible alert `172:4729`.
- Limitation: property/tree verification only; no rendered screenshot or interactive testing yet.

## F-008 — non-color active-navigation indicator

- Change: applied a 2px inside bottom stroke in `brand/cobalt` to the active item in seven `HeaderNavCapsule` variants (`64:1050`, `64:1059`, `68:1113`, `155:1732`, `155:1737`, `155:1746`, `155:1763`); the `Active=None` variant was left without an indicator. Updated DS description `62:1040` to describe the indicator and semantic current-page handoff.
- During inspection, GuestCatalog showed both Home and Catalog with active styling. Cleared the Home fill (`155:1765`) and restored its inactive text style and `text/secondary` binding (`155:1766`).
- Read-back: all seven stroke writes and variable bindings reported success; node reads returned strokes. Existing instances `70:1141` and `66:1086` inherit the expected stroke; in `70:1141` only Catalog has the active treatment. DS description was re-read successfully.
- Limitation: Figma structural verification; visual rendering, keyboard behavior and semantic state in application require independent testing.

## F-030 — role and availability action examples

- Added existing Button-component instances to the existing Sprint 2 role strip `70:1456`: guest login `209:1053`, owner edit `209:1055`, and disabled unavailable `209:1057`. Labels and roles follow the existing cards `70:1464`, `70:1467`, `70:1459`; no new endpoint or transaction was added.
- Read-back after each addition confirmed the intended parent, label and 44px height; the unavailable instance reports `State=Disabled`. The strip reflowed from 176px to 230px high. Expanded section `70:1325` to 1968px and re-read it and following section `70:1490`: vertical gap is 18px.
- Status: compact desktop and mobile variants supplied; these are not complete role-specific product-detail pages or tested flows. Owner-action conditions and final role/availability handoff still need review against approved requirements.

## IR-008 — prototype navigation hit areas

- Replaced broad body reactions with the same navigations on the visible account-switch text nodes: `156:1995` → `156:2027`, `156:2056` → `156:1978`, and expired-session `156:2110` → `156:2027`.
- Read-back after each addition resolved its destination. Removed former click reactions from body frames `156:1983`, `156:2032`, `156:2098`; each read-back showed only the corresponding text-node reaction in the subtree. Other prototype reactions were not replaced.
- Limitation: connection definitions verified, but no interactive click-through or keyboard behavior was tested.

## F-030 — compact mobile role examples

- Added three 390px-wide role examples in section `70:1325`: guest `209:1062`, owner `209:1067`, unavailable `209:1072`. They contain visible explanatory copy and existing Button instances `209:1065`, `209:1070`, `209:1075`; unavailable uses `State=Disabled`. Copy follows existing role-strip rules.
- Read-back after creating each frame confirmed the labels, state and 44px button height. Applied existing local text styles and bound background, text, padding and spacing to existing variables; all binding/style tool responses reported verified. Final reads show each frame 390×162 at y=1370, below the preceding desktop frame (bottom y=1354) and above the role strip (y=1713). No overlap was found among these inspected bounds.
- Limitation: compact examples, not full role-specific pages; rendered appearance, responsive scaling, accessibility semantics and click behavior were not independently tested.

## DEC-16 / F-014 — approved date presentation (2026-12-30)

- User explicitly approved Jalali selection/display, Tehran display timezone, timezone-aware storage/processing and ISO 8601 UTC JSON. Recorded in `docs/phase2/04-open-decisions.md`; no peer co-signoff or endpoint contract is asserted.
- Replaced detail-frame placeholder texts `70:1360`, `70:1361`, `73:1785`, `73:1786` with illustrative Jalali dates and Tehran time; re-read each text. These are examples, not server data.
- Updated create/edit scheduling guidance `70:1643`, `70:1666`, `170:2618`, `170:2633`, and eight DateTime instance placeholders (`172:5016`, `172:5026`, `172:5144`, `172:5113`, `172:5011`, `172:5031`, `172:5139`, `172:5118`) to identify Jalali date selection. Re-read each property. Locked-date labels `70:1722` and `75:1887` and DS example `28:543` now identify Jalali/Tehran.
- Property reads of six representative input texts reported one 24px-high line within 44px fields; desktop and mobile detail text reads reported single 18px lines. These are structural measurements, not a visual screenshot.
- Limitations: the Figma fields are static DateTime instances; a Jalali calendar popup, keyboard interaction, runtime conversion, and JSON interoperability were not implemented or tested. Implementation and OpenAPI changes require their own approval gates.
- Additional sample check: Windows `PersianCalendar` and `Iran Standard Time` converted illustrative 1405/10/11 14:30 Tehran to `2027-01-01T11:00:00Z`, and 1405/10/12 14:30 to `2027-01-02T11:00:00Z`. This validates the sample relationship under that platform's calendar/time-zone data; application conversion was not run.
- Screenshot retry for scheduling frame `70:1665` did not complete and was terminated; no rendered visual verification was obtained.

### Jalali selector reference examples

- Added static reference examples in Sprint 2 create section `70:1580`: desktop `209:1080` and mobile `209:1082`. Both show sample Jalali day ۱۱, month دی, year ۱۴۰۵ and ۱۴:۳۰ Tehran using existing select/DateTime instances. They illustrate the approved decision, not live data.
- Read-back verified sample labels and 44px controls; the mobile year/month/day text nodes each measured 24px high inside 44px fields. After applying existing text style and background token, desktop frame measured 900×92 and mobile 390×144 at y=990. The preceding desktop frame ends at y=972 and the next begins at y=1170; the two new frames have no bounding-box overlap.
- These examples are static references, not linked to input fields as a functional calendar popup; dropdown menus, validation, keyboard behavior, rendering and runtime conversion remain untested.

## F-008 — user-requested removal of bottom indicator

- The user removed the bottom strokes from the Design System navigation variants. Subsequent reads of all variants in `66:1074` showed no active-item strokes, and inspection of the available Sprint 1 and Sprint 2 section trees showed that their HeaderNavCapsule instances likewise had no active-item strokes. No additional instance strokes needed removal.
- Updated Design System note `62:1040` to remove the obsolete 2px bottom-indicator instruction while retaining the semantic current-page handoff. Its text was re-read after the change.
- Scope: the inspected Design System sections, Sprint 1/2 sections and four Sprint 1 prototype frames. Sprint 3/4 page reads timed out; no claim about those pages. Rounded filter chips retain their full 1px borders, which are distinct from the removed bottom-only navigation indicator.

## Visual verification — Design System and Sprints 1–2

- After the Figma window was raised, Figma MCP rendered and the reviewer visually inspected the Design System navigation-variant section `62:1037` and App Shell section `28:409`, plus 30 desktop/mobile screen and prototype frames within Sprints 1 and 2. No bottom-only active-navigation stroke was observed in the rendered navigation examples.
- Inspected Sprint 1 frames: `45:718`, `50:875`, `51:970`, `32:638`, `32:685`, `49:831`, `50:855`, `48:794`, `51:934`, `52:976`, `156:1978`, `156:2027`, `156:2059`, `156:2093`.
- Inspected Sprint 2 frames: `70:1131`, `70:1326`, `70:1400`, `70:1491`, `70:1581`, `156:1813`, `70:1670`, `170:2528`, `70:1270`, `70:1382`, `70:1470`, `70:1567`, `70:1654`, `156:1886`, `70:1728`, `170:2476`.
- The screenshots were rendered through MCP for visual inspection at 0.6–0.7 scale; they were not saved as persistent artifacts. This confirms the reviewed static frames, not every possible interactive state or runtime implementation. No Figma mutation was needed during this visual review. Sprint 3 and 4 were out of scope.
