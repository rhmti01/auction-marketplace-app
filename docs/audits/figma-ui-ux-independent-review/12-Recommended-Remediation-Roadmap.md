# Recommended remediation roadmap

1. **Evidence baseline:** capture Figma version, full page inventory and original-to-current change history where available; re-evaluate all 42 claims. Owner: design audit. Exit: reproducible evidence and current status for each finding.
2. **Decision gate:** apply approved DEC-16 in dependent technical contracts before date-dependent implementation. Owner: product/architecture. Exit: approved contract and tests. Other work is not automatically blocked.
3. **Workflow specifications:** trace approved scope to guest/account/catalog/seller/auction states, validation, recovery and permission-dependent views. Owner: product/design. Exit: approved state matrix with named owners; no inferred features or contracts.
4. **Accessibility and responsiveness:** inspect actual desktop/tablet/mobile frames and prototype, measure contrast and targets; test keyboard, assistive technology, zoom and Persian bidi in runtime. Exit: reproducible results and prioritized confirmed defects.
5. **Handoff:** regenerate scores and backlog using current evidence; validate component/variant/token bindings and testable acceptance criteria. Exit: reviewer sign-off per feature, rather than a global readiness score from static frames.

## Retry priorities

Inspect and correct the intended initial mobile login state (IR-007), then test whether prototype form-body click hotspots interfere with fields or submit controls (IR-008). Retire or reverify stale historical blockers before using the prior backlog. DEC-16 has been approved; preserve separate contract and other decision gates.
