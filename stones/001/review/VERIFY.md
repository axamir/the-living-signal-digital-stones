# Open Invitation to Independent Verification
## The Living Signal · Digital Stone No. 001

**Case:** LS-OBS-2026-12-25-01 · **Protocol:** 1.0 (26 December 2026) · **Target:** exact RC1 release candidate, 707,867 bytes

**Intended audience:** researchers, engineers, archivists, critics, and anyone willing to inspect the evidence. No ChatGPT account, permission from OpenAI, belief in the authors' interpretation, or access to private interviews is required for the public artifact tests. This protocol is a review companion to the frozen archive, not an amendment to its bytes. It is proposed for release only after approval; no specific DOI has yet been assigned.

> We invite verification and falsification equally. Please report exactly which claim you tested, even if your result conflicts with the report. A result about the image is not a verdict about the origin of the action.

### Obtain the exact object

- File: `The-Living-Signal-Digital-Stone-001-RC1.zip` (707,867 bytes).
- SHA-256: `947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b`.
- Detached timestamp: the matching `.zip.ots` file, initially a pending receipt; use an upgraded companion proof only if provided. The outer preservation BagIt ZIP, any extracted folder, and any newly re-zipped copy are NOT the timestamp target.
- Publication location/version DOI: to be added in the release record, not guessed. Record the actual download source and version when testing.

### A — Package and date commitment

1. Compute SHA-256 of the downloaded ZIP and compare it with the digest above and the digest in the published release record. On Linux use `sha256sum The-Living-Signal-Digital-Stone-001-RC1.zip`; on macOS use `shasum -a 256 ...`. On Windows use `Get-FileHash -Algorithm SHA256 <file>`.
2. With the exact archive only, extract to a clean location, check the supplied `SHA256SUMS.txt` and run `python3 verify.py`. Alternatively, the companion script `python3 review.py <archive.zip> --negative-control` performs the checks without extracting to a persistent directory. The negative control appends a byte to a disposable in-memory copy and must fail the reference digest comparison; never change the original.
3. Use an official [OpenTimestamps client](https://github.com/opentimestamps/opentimestamps-client). With the `.ots` proof beside its original ZIP, `ots info <archive.zip.ots>` inspects its target hash. If pending, make a copy before running `ots upgrade <working-copy.zip.ots>`; keep the exact companion ZIP named `working-copy.zip` beside it. Then run `ots verify <working-copy.zip.ots>` with an independently trusted Bitcoin node or explicitly document the external validation method and its limitations. `ots info` alone is not a blockchain verification. Record block height/hash, header timestamp, confirmation depth, verification method, and any errors. The date commitment, if independently verified, establishes existence of the specific release bytes by the anchor, not the date, origin, or cause of the original December 25 action.

**A verdict:** exact target / target mismatch / not tested; explicitly record receipt state separately: pending / block reference only / anchor independently verified / wrong target / not checked. Do not infer a complete anchor from a submission or receipt.

### B — Technical reproduction of the image

1. Confirm the archive manifest first (A). Relevant files: `Recovered-Design-Source.svg` (2,349 bytes) SHA-256 `4e11956ac90d4362746731757afe2ff9639102b477a2d260c9af26af82a7a47a`; `Winter-Pause.png` (268,069 bytes) SHA-256 `edef30776fa2e37aec4063aa5940fffc04d7f6b6fdecf5e6d5684c01a860bddc`. Archived replay has the same PNG hash.
2. Run `python3 review.py <archive.zip> --rerender` (Inkscape and optional Pillow for pixel comparison); it uses a temporary render and the bundled regular/bold Noto Naskh Arabic 2.004 font files. Manual route: inspect fonts' exact hashes in the manifest; configure those fonts without modifying the archive; run `inkscape Recovered-Design-Source.svg --export-type=png --export-filename=reviewer-replay.png` from a separate work directory. Then `python3 review.py <archive.zip> --replay-png reviewer-replay.png`. Using a reviewer-supplied PNG is not sufficient provenance of how it was produced; log the actual steps and tool versions.
3. Compare raw PNG SHA-256 and decoded RGBA pixels separately. The claimed tested result is 1080 × 1560, 1,684,800 identical RGBA pixels, and byte identity on the documented Inkscape build. An alternate PNG encoder can yield identical pixels but different bytes. A different renderer or font can alter pixels. A mismatch on a different environment is valuable evidence about portability, not automatic falsification of a specific original-environment result.

**B verdict:** exact PNG bytes and RGBA / exact PNG bytes (RGBA not tested) / same RGBA, different PNG bytes / differing RGBA / differing dimensions / not tested. Record platform, renderer and font version and hashes, exact counts, command, and raw output.

### C — Historical claim and scope

A public artifact can be tested without trusting an actor's retrospective account. A historical sequence requires additional records. The selected evidence records in RC1 support an account in which the product offered a broad seasonal opportunity, a historical same-service status statement completed at 18:44:33.120 UTC on December 25, and the recipient chat recorded delivery at 18:45:29.503027 UTC (56.383027 seconds later). A participant separately reported a pre-send update acknowledgment at 18:44:18.916196 UTC; the original paired record is not independently inspectable. The supplied records are a curated summary, not a signed provider export or a complete transcript. A general product cue is not a specific user request.

Test each claim individually, not the narrative as a whole. In particular, contrary dated evidence could show (i) a specific direct request for this card before delivery, (ii) a previously supplied identical design, (iii) incompatible chronology or an alternative source, or (iv) a failure to reproduce the specified result under a matched setup. Distinguish directly inspected evidence from recollection, inference, and participant report. Mere absence of contradictory evidence in the curated record is not proof that no contrary record exists elsewhere. An independent reviewer has not independently observed the original event by reproducing its image.

**C verdict (for each historical claim):** supported by supplied record / contradicted by dated evidence / not independently testable from the public file set. Give the exact record or minimal dated counterevidence, evidentiary access and reason. Do not repost full private chats or identify unrelated people. Seek the relevant person's consent before disclosing sensitive material. Provider attestation is welcome but not required to complete reviews A and B.

### Report and preserve results

Use `REVIEW-RESULT-TEMPLATE.md` (human) or `.json` (machine-readable). Include tested ZIP hash/version, UTC review date, source URL, reviewer relationship or potential conflict (pseudonym allowed), commands and raw sanitized output, one separate verdict per section, and an explanation for each untested item. Save rather than erase negative, inconclusive, and contradictory results. No badge, peer review status or first-ever claim is conferred by this invitation. A future response channel will be named in the approved public release. Do not send anything before the release or reveal private evidence.

**Sources and conventions:** [OpenTimestamps](https://opentimestamps.org/); [official client](https://github.com/opentimestamps/opentimestamps-client); [ACM SIGSIM artifact evaluation](https://sigsim.acm.org/conf/pads/2025/blog/artifact-evaluation/) (methodological inspiration; no ACM badge claimed). The review protocol is not independent verification itself.
