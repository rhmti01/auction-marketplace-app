# Review methodology

Evidence hierarchy: (1) live read-only Figma node properties where retrieved, (2) the decision register and approved decisions, (3) historical audit claims and DRAFT requirements as leads. Observations, inferences and recommendations are separated. A named frame's omission is not proof a flow is absent elsewhere. A historical claim contradicted now is classified INCORRECT **for current state**, not proof it was false when written.

Inventory: all 16 previous Markdown files and four data files were read; JSON and CSV were parsed. Git index held 20 staged additions. Figma bridge list_files and get_metadata returned one file and five pages; targeted get_node reads succeeded for mobile profile, mobile catalog, mobile create/form body, button set and a password variant. Some node and page reads timed out; Figwright ping reported no connected plugin. No independent user tests or interactive Figma prototype execution were performed; a later read-only prototype-connection scan is documented below. The previous audit claims 18 sections/1,889 nodes and later visual exports; those claims are not this review's coverage.

The prior data comparison checks IDs and shared fields, numeric screen means and severity totals. It does not verify narrative claims, reproducibility of claimed screenshot experiments, or whether a design satisfies users. WCAG is a reference, not a conformance certification.

ISO scoring rubric: 1 critical problems, 2 significant problems, 3 partially satisfactory, 4 good, 5 excellent. A principle is scored only with sufficient current representative workflow evidence; otherwise NOT_ASSESSED (not zero). This is an audit rubric, not an ISO scoring method. Static observations alone cannot establish usability.
Evidence is a point-in-time read of the connected Figma document; no historic snapshot or change history was available. Node IDs are local references, not proof of runtime behavior. See [limitations](13-Evidence-and-Coverage-Limitations.md).

## Retry and evidence scope

A second pass retrieved Sprint 1 desktop/mobile registration, login, profile, landing and 404 frame trees; Sprint 2 catalog, both detail modes, seller inventory, locked/unlocked edit and auction/direct create trees. `get_prototype_connections` scanned Sprint 1 page 27:2: 647 nodes, not truncated, four flow starting points and six nodes with connections. These are Figma reaction definitions, not executed usability tests. The review did not inspect all five page trees, runtime implementation, or users. An attempted screenshot of 156:1978 did not complete and was terminated.
