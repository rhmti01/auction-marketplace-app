# Independent findings register

The eight findings below are supported by cited records. IR-007 and IR-008 describe design/prototype risks; their runtime behavior and user impact are unverified.

## IR-001 — Documentation defect (HIGH)

Observation: The 2020 assessment uses an older seven-principle framework and omits User Engagement.

Evidence: Previous 01-Audit-Scope-and-Methodology.md section 3 and 06-ISO-9241-Evaluation.md.

Recommendation: Reassess all seven 2020 principles with explicit criteria and current evidence.

## IR-002 — Stale evidence (HIGH)

Observation: The previous two S0 findings do not describe the currently inspected frames.

Evidence: Sprint 1 51:934 inputs 174:5151, 174:5156, 174:5161; Sprint 2 70:1657 label 73:1850 and input 172:5036.

Recommendation: Timestamp and revalidate every old finding against a stable design version before prioritizing.

## IR-003 — Stale documentation (HIGH)

Observation: Claims of zero component adoption, zero text-style binding, and unused spacing variables do not hold for inspected current nodes.

Evidence: Sprint 1 51:934 instance 172:4891; text 51:941 has textStyleId; frame 51:939 binds space/14; Sprint 2 70:1270 instance 174:5400.

Recommendation: Re-run a documented current census rather than infer a new global percentage from samples.

## IR-004 — Decision gate (HIGH)

Observation at audit time: Auction date serialization and display were undecided; catalog draft contained stale decision labels.

Evidence: At audit time, docs/phase2/04-open-decisions.md marked DEC-16 OPEN; the user approved it on 2026-12-30.

Recommendation: Apply approved DEC-16 through separate technical-contract and implementation gates.

## IR-005 — Unverified remediation (MEDIUM)

Observation: The previous backlog recommends broad fixes without distinguishing current status and requirements; password recovery was deferred and 16px input is not itself a universal WCAG AA requirement.

Evidence: Previous F-011 and F-029; docs/phase2/04-open-decisions.md DEC-04 APPROVED.

Recommendation: Separate product decisions, design-system policy and WCAG criteria, and revalidate before prescribing changes.

## IR-006 — Traceability gap (MEDIUM)

Observation: Responsive follow-up is excluded from original 42 counts and data files, leaving two reporting baselines.

Evidence: Previous 00-Executive-Summary.md Subsequent responsive and visual review; 08-Responsive-and-RTL-Audit.md and 09-Component-and-State-Coverage.md.

Recommendation: Version the follow-up, assign stable finding IDs and include provenance and scope in all aggregates.

Machine-readable copy: [independent-findings.csv](independent-findings.csv).

## IR-007 — Design-state inconsistency (MEDIUM)

Observation: A frame named Mobile Default Login includes a visible invalid-credentials alert before any depicted login attempt.

Evidence: Sprint 1 frame 156:1978, form body 156:1983, visible alert 172:4735 and text I172:4735;28:240; parent/child bounds place alert within form.

Recommendation: Separate clean default from invalid-credential state and verify initial flow behavior; confirm intended state with design owner.

## IR-008 — Prototype specification risk (MEDIUM)

Observation: Prototype click reactions are attached to whole login and registration form-body frames, routing between the two screens.

Evidence: Sprint 1 prototype scan 27:2: 156:1983 ON_CLICK navigates to 156:2027; 156:2032 ON_CLICK navigates to 156:1978.

Recommendation: Test click targets in prototype and attach navigation to intended controls if broad hit areas interfere; do not infer runtime implementation behavior.

## Post-review status

The observations above preserve the pre-remediation audit snapshot. Subsequent Figma changes and verification are recorded in [the remediation log](14-Figma-Remediation-Log.md); DEC-16 was subsequently approved on 2026-12-30.
