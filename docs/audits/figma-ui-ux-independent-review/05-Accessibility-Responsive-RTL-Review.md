# Accessibility, responsive and RTL review

WCAG 2.2 AA is a reference. Inspected registration input 172:4816 is 44px high with 16px text; this is one instance, not a conformance result. Profile uses separate visible text labels and input instances; programmatic label association is not established in Figma. Error alert 174:5466 provides text, but announcement, field linkage, focus and recovery are unverified. Contrast, non-text contrast, target spacing/exceptions, keyboard operation, focus visibility, accessible names, status announcements, zoom and assistive technology require measurement and runtime testing. WCAG 2.5.8 uses a 24 CSS pixel minimum with exceptions; 44px is a stronger design-system target, not the AA minimum. A 16px input font may help mobile zoom behavior but is not a blanket WCAG AA requirement.

The inspected frames are mobile 390px. Desktop and tablet layout, breakpoints, overflow, dynamic resizing and touch operation were not independently validated. The earlier 768px resize experiment is historical, and its clipping may be a property of resized fixed design frames rather than deployed responsive behavior.

Persian labels and RTL alignment appear in the inspected create and profile nodes. Hug-sized LEFT-aligned text 51:936 does not alone establish visible misalignment; mixed Persian/English, dates, numbers, currency, directional icons, wrapping and bidi isolation need targeted design and browser tests. No full RTL compliance claim is possible.
Evidence is a point-in-time read of the connected Figma document; no historic snapshot or change history was available. Node IDs are local references, not proof of runtime behavior. See [limitations](13-Evidence-and-Coverage-Limitations.md).

## Retry additions

Registration desktop 32:638 and mobile 32:685 provide field labels and password/phone guidance; current text inputs sampled in these frame trees use 16px text. Sprint 2 catalog desktop 70:1131 and mobile 70:1270 both have search, category controls and empty-result copy. These structural observations do not verify focus, reading order, touch hit targets or behavior at intermediate widths. The Sprint 1 prototype scan found broad form-body click reactions; inspect actual focus and pointer behavior before deriving an accessibility defect (IR-008).

## Targeted design-system checks

Active nav 63:1041 uses color to distinguish Home (active fill 64:1050 and text 64:1051), consistent with 62:1040's color-only description. Verify an additional visible cue and programmatic current-page state; the node structure alone does not prove a WCAG failure in the application. Dark swatch labels 28:106 and 28:120 now use #0B1220 on #10B981 and #EF4444 respectively; old white-on-color contrast claims do not describe these nodes. Full contrast, color-space rendering and all dark interactive controls remain unmeasured.
