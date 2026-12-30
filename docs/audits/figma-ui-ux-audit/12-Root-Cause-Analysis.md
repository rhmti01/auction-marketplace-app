# Root-Cause Analysis

Five systemic root causes explain **>75% of all 42 findings**:

1. **Manual Raw-Frame Screen Authoring Instead of Component Instantiation**
   - Resolves downstream: `F-001`, `F-002`, `F-004`, `F-010`, `F-011`, `F-012`, `F-027`, `F-039`.
   - Enforcing `Atom / Button`, `Atom / InputField`, `Molecule / Alert`, and `Molecule / Pagination` immediately guarantees 44px touch targets, 16px mobile inputs, ≥12px helper/error copy, and consistent labels/icons.
2. **Unbound Design System Foundations (Styles & Variables)**
   - Resolves downstream: `F-005`, `F-006`, `F-020`, `F-021`, `F-022`, `F-034`.
   - Binding the 11 Text Styles, Spacing/Radius tokens, and semantic stroke variables turns static frames into a true maintainable design system.
3. **Retrofitted Dark Mode Architecture**
   - Resolves downstream: `F-003`, `F-007`, `F-022`, `F-042`.
   - Merging `Color / Dark` into a native `Dark` mode inside `Color` fixes mode switching, missing tokens, naming parity, and unverified Dark contrast.
4. **Static Wireframing Without Prototyping, States, or Dev Mode Handoff**
   - Resolves downstream: `F-013`, `F-014`, `F-015`, `F-028`, `F-029`, `F-030`, `F-031`, `F-032`, `F-033`.
   - Adding a formal state checklist + Dev Mode annotation pass eliminates TBD copy and missing conditional views before frontend coding begins.
5. **Insufficient QA Pass on Mobile Frames**
   - Resolves downstream: `F-001`, `F-002`, `F-024`, `F-036`, `F-037`, `F-038`.
   - Every S0 blocker and every copy-paste/naming defect occurred inside Mobile or duplicated frames.
