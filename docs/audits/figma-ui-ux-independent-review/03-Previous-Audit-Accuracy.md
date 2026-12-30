# Previous audit accuracy

The 42-item [comparison CSV](previous-vs-independent-comparison.csv) classifies every historical finding for the **current** design. INCORRECT means the quoted current-state assertion is contradicted, not that its historical observation was fabricated. PARTIALLY_CONFIRMED does not endorse every clause, severity, cause or recommendation. NOT_VERIFIABLE means evidence was insufficient; it is not a pass. There is no basis to declare duplicate findings without inspecting each target.

Current evidence directly contradicts F-001, F-002, F-004, F-005 and F-006. F-016's seven-variant statement is stale: set 25:181 now has 34 children, including hover, focus and loading examples. F-019's blanket missing password-family claim is stale. F-039's radio glyphs are present, but do not prove runtime accessibility failure. Previous estimates of S0 impact and priorities are consequently unsafe as a present backlog; no independently measured severity replacement for the unverified items is asserted.

The report's own descriptions of copy-paste, time-saving shortcuts, author intent or causation are hypotheses unless supported by change history or interviews. F-029's recovery recommendation must respect DEC-04's explicit deferral. At audit time F-014 did not authorize a date format while DEC-16 was OPEN; the user subsequently approved DEC-16 on 2026-12-30. The draft catalog spec's OPEN annotations on several other decisions are stale relative to the register; see IR-004. No independent screenshot or prototype coverage supports a conclusion on other missed critical usability issues.
Evidence is a point-in-time read of the connected Figma document; no historic snapshot or change history was available. Node IDs are local references, not proof of runtime behavior. See [limitations](13-Evidence-and-Coverage-Limitations.md).

## Retry findings

Current Sprint 1 and 2 evidence adds several corrections: direct-sale create and unlocked edit frames exist (F-031/F-032); desktop/mobile registration hints exist (F-027); current landing links include catalog actions (F-025); both 404s have headers (F-040 is only partially confirmed); and current registration/profile examples match (F-038). Navigation set 66:1074 has MyAuctions/MyOrders variants (F-017). Current auction detail retains a date placeholder but has active badges (F-014); seller inventory shows search and status labels (F-033). F-030's role conditions are indeed prose cards in the inspected strip. All current classifications and limitations are in the comparison CSV.

F-015's assertion of zero prototype flows is stale: page 27:2 has four flow starts and six connected nodes. This does not imply flows are complete, correctly wired, or tested.

### Additional design-system checks

F-007's cited green/red swatches now use #0B1220 text, not white; F-022's dark strip has dark-variable bindings; F-023's pagination middle state is a component with a previous control; and F-018's cited helper is generic. F-008's color-only active treatment is confirmed in the current design-system description and Home variant, but WCAG conformance and programmatic selected state remain unassessed. Selected formerly small mobile input text and logos are now 16px and 32×32 respectively; this is not a new file-wide census. F-041 describes an intentional footer omission, not an established defect.
