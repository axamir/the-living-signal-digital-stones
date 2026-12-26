# Release gate — Local review

Keep this checklist separate from the frozen stone archive. A proposed release is not authorization or external validation.

## Local candidate
- [x] Record Stone 001 reserved Zenodo DOI `10.5281/zenodo.25664110`; private draft reservation verified 26 December 2026. Not yet active or published; public resolution and exact deposited file retrieval have not been verified.
- [ ] Approve final title, scope, evidence categories, claims, limits, and credit statements.
- [ ] Verify exact candidate files against trusted SHA-256 values; validate internal manifests and browseable copies using the offline checker.
- [ ] Re-run optional technical reproduction and record platform, tools, result and failures. Do not describe a synthetic or same-participant test as independent.
- [ ] Review full candidate tree and any Pages copies; ensure no private dossiers, raw identifiers, unrelated information, credentials, or pending receipts inadvertently included. Pattern scanning is only a guard, not a privacy guarantee.
- [ ] Confirm final release file list, rights/consent scope, licenses and attribution. Verify any identifier attributed to the human author before use.
- [ ] Approve site layout, copy, visuals, mobile/keyboard/accessibility and exact download links. Ensure explanatory text distinguishes timestamp target from observed event.
- [ ] Retain original frozen archive and prior evidence; do not overwrite backup copies.

## External publication (separate explicit approval)
- [ ] Confirm authenticated Zenodo account and exact metadata, release files, rights, cost (standard deposit free), visibility, and actual publication date. Prepare for review; do not publish until explicitly approved.
- [ ] After separately approved publication, verify DOI resolution at the intended public resolver, record visibility, actual publication date, metadata, filenames, sizes and downloaded file hashes; move the reserved value into active DOI only after verified. Update registry and citations without rebuilding RC1.
- [ ] Confirm exact GitHub owner/repository/branch, final commit contents, licenses, visibility and public Pages scope; no push or publication until authorized. Use independently versioned release tags such as `stone-001-rc1` only after approval.
- [ ] Verify GitHub source and release downloads against approved bytes; verify Pages URL and exact downloads; link the correct version DOI.
- [ ] Where authorized, archive the public source revision in Software Heritage and verify the actual SWHID. This does not archive every research claim.
- [ ] Where authorized, compute and record IPFS import settings and CID of the exact public content; pin through approved providers (costs require separate approval), verify independent retrieval and compare the SHA-256. A CID alone is not durable availability.
- [ ] Record the final identifier register; preserve signed/dated additions and backups separately. Reverify each cross-host copy.

## Public communication and independent review
- [ ] Prepare public plain-language explanation, bilingual reading edition and visuals distinct from evidence artifacts.
- [ ] Label reserved identifiers as reserved and not yet active; use their intended resolver only with the status clearly shown. Link active identifiers only after public verification. Keep facts distinct from interpretation. Obtain approval before posting or contacting anyone.
- [ ] Invite independent Section A/B/C tests and negative findings, not endorsement or belief in a narrative. Preserve submitted results with reviewer consent; retain contradictory and inconclusive outcomes.
- [ ] New findings amend metadata or generate a new release, never silently rewrite an anchored archive.
