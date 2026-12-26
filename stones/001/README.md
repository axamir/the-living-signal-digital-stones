# Stone 001 · Before the Prompt

**Case LS-OBS-2026-12-25-01** · Observation: 2026-12-25 · Record revision 2.2 · Release 1.0-RC1

One observed episode of proactive delivery of a personal winter keepsake. The scope is the retrieved preceding conversation: no specific direct request for this artifact appears there. A broader product-provided opportunity preceded the specific proposal. This is a retrospective observation, not a controlled cognitive test.

![Original preserved delivery: Winter Pause](source/Winter-Pause.png)

## Read

- [Complete report](source/Before-the-Prompt.md) · [HTML reading copy](source/Before-the-Prompt.html)
- [Curated evidence record](source/Evidence-Record.json) · [Exact recovered design source](source/Recovered-Design-Source.svg)
- [Technical reproduction environment](source/Reproduction-Environment.md)
- [Independent review protocol](review/VERIFY.md) · [Review result template](review/REVIEW-RESULT-TEMPLATE.md)

## Obtain the published frozen release

The five files in [release/](release/) are the exact published set, 726,219 bytes in total. They must not be edited. The fixed ZIP target is 707,867 bytes. [Zenodo exact-version DOI](https://doi.org/10.5281/zenodo.25664110) · [Concept DOI](https://doi.org/10.5281/zenodo.25664109). All five public downloads matched the pinned SHA-256 values.

| File | Role |
|---|---|
| [The original RC1 archive](release/The-Living-Signal-Digital-Stone-001-RC1.zip) | Exact preservation and reproduction target |
| [Detached SHA-256](release/The-Living-Signal-Digital-Stone-001-RC1.zip.sha256) | External archive digest |
| [Upgraded .ots receipt](release/The-Living-Signal-Digital-Stone-001-RC1.zip.ots) | Bitcoin attestation for the exact ZIP |
| [Timestamp verification report](release/Digital-Stone-001-Timestamp-Verification-2026-12-26.md) | Verification method and limitations |
| [Independent verification companion](release/Digital-Stone-001-Independent-Verification-v1.zip) | Protocol, tools and review templates |

Archive SHA-256: `947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b`

## Later timestamp result

The upgraded receipt commits to the exact archive in Bitcoin block **981689**, header timestamp 2026-12-26 13:32:07 UTC (a miner-provided value). Two public explorer headers matched the verified proof; eight confirmations were observed at the verification check. This was public-explorer-backed header verification, not local full-node verification. It does not establish the exact historic time, causality or authorship of the December 25 event.

RC1's archived README and paper describe its then-pending timestamp/publication state. Those historical bytes are deliberately unchanged. This index and the separate verification report describe the later confirmed receipt without rewriting the frozen package. Zenodo published the exact five-file deposit on 26 December 2026, with record creation at 19:59:07 UTC (23:29:07 Iran time). Both the exact-version and concept DOI resolved publicly; each of the five uploaded files was downloaded without sign-in and matched the pinned SHA-256. SWHID and CID remain unset. This later metadata does not change the original frozen paper, record, or archive.

## Verify

From the repository root:

```sh
python3 verification/check_release.py
python3 stones/001/review/review.py stones/001/release/The-Living-Signal-Digital-Stone-001-RC1.zip --negative-control
python3 stones/001/review/review.py stones/001/release/The-Living-Signal-Digital-Stone-001-RC1.zip --rerender
```

Run the last command with Inkscape and Fontconfig; Pillow is optional for a separate decoded-pixel comparison. Use the companion's `VERIFY.md` to review the proof with an independently trusted Bitcoin node and to record separate A/B/C verdicts. The exact render equality is repeatable technical evidence, not an independently authenticated event record.

The frozen release is a verified public Zenodo deposit. See the [scoped rights declaration](../../LICENSES.md); independent review remains pending.
