# Workflow and state coverage

| Workflow | Direct current evidence | Missing evidence / decision |
|---|---|---|
| Profile and password | 51:934 contains profile fields, three password input instances, error alert, save and logout buttons. | Actions, accessible labels, success/loading, session expiry and recovery. DEC-04 defers self-service recovery. |
| Registration | 32:685 is a mobile registration frame with input instance 172:4816. | Full validation, success, other viewports, flows and interactions. |
| Catalog | 70:1270 mobile catalog frame and header button instance. | Search/filter, categories, no-results, seller/guest, errors, pagination and runtime behavior require full inspection. DEC-27 approves 12 per page. |
| Create product | 70:1654 shows both sale-mode labels and auction fields; 70:1657 groups price label and input. | Direct conditional state, submission, invalid/duplicate input, upload and success require inspection. DEC-16 was subsequently approved; date-picker interaction and the dependent technical contract still need verification. |
| Edit product | Locked desktop/mobile 70:1670 and 70:1728 and unlocked desktop/mobile 170:2528 and 170:2476 have been retrieved. | DEC-07 and DEC-08 specify edit/freeze rules; interaction, server-facing behavior and all states remain untested. |
| Auction and orders | Only page names 27:4 and 27:5 verified; node reads timed out. | Upcoming/active/ended, no bids, winning/losing, bid feedback and order states not assessed. Cancellation and minimum increment require scope/decision verification. |

DRAFT criteria AC-01 and AC-06–09 are useful traceability leads, not independent authorization. The decision register supersedes stale OPEN labels in the catalog draft. Future sprint pages do not establish shipped functionality.
Evidence is a point-in-time read of the connected Figma document; no historic snapshot or change history was available. Node IDs are local references, not proof of runtime behavior. See [limitations](13-Evidence-and-Coverage-Limitations.md).

## Retry: specific state and flow observations

- Registration mobile 32:685 now includes ASCII-phone guidance 156:2026 and password guidance 156:2025. Login desktop 49:831 has registration-success alert; mobile 50:855 shows invalid credentials. Separate mobile 156:2093 describes expired session. The named default mobile login 156:1978 nevertheless includes invalid-credentials alert 172:4735 (IR-007).
- Create section 70:1580 contains direct-sale desktop 156:1813 and mobile 156:1886 with fixed-price controls and no displayed auction-date controls in the returned trees. Locked edit frames include description, category and upload controls; unlocked frames 170:2528 and 170:2476 also exist. This establishes frame contents, not working transitions or business validation.
- Auction detail 70:1326 / 70:1382 includes base price and highest-bid labels, active badges 156:1932 / 156:1935, and a stated later-sprint bidding placeholder. DEC-16 now specifies Jalali UI, Tehran display and UTC ISO 8601 JSON; date-picker behavior remains unverified. Section 70:1456 gives guest/owner/unavailable conditions as prose cards. Seller inventory 70:1491 / 70:1567 includes search, status labels and empty examples.
- Prototype scan 27:2 finds four flow starts and six connected nodes, including clicks on login and registration body frames. It does not demonstrate successful login, submission or error recovery; other pages remain unscanned.
