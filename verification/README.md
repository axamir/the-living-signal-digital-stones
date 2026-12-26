# Verify before trusting a release

From this repository root:

```sh
python3 verification/check_release.py
python3 verification/check_release.py --negative-control
python3 verification/check_release.py --site
```

The checker reads registry metadata, confines paths to the repository, checks the exact approved candidate file list, expected size/hash, detached archive checksum, archive payload manifest and byte identity of browseable copies. It can also check site downloads if present. The negative control appends a byte to an in-memory copy only. The checker performs a conservative text/path hygiene scan outside the curated archive; it cannot establish that every disclosure is authorized or every file is safe for all audiences. Manual approval remains mandatory.

For test of Stone 001 image reproduction:

```sh
python3 stones/001/review/review.py stones/001/release/The-Living-Signal-Digital-Stone-001-RC1.zip --rerender
```

The companion verifier runs without network and may use installed Inkscape, isolated bundled fonts, and optional Pillow. Read the structured result: byte equality, decoded-pixel equality and historical interpretation are different outcomes.

For full original RC1 script execution, first extract the exact ZIP into a new disposable directory, then run `python3 verify.py --rerender` within that complete extraction. Never run the original manifest checker against the browseable partial source tree.

To verify the separate upgraded proof against a synchronized Bitcoin node using the official OpenTimestamps client:

```sh
cd stones/001/release
ots info The-Living-Signal-Digital-Stone-001-RC1.zip.ots
ots verify The-Living-Signal-Digital-Stone-001-RC1.zip.ots
```

The core offline checker validates proof bytes only and does not contact any external service. Bitcoin validation must be reported separately. The preserved historical report and later verification record describe the distinction between pending and confirmed proof. No checksum or timestamp validates the full historical narrative.
