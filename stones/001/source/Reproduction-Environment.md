# Reproduction environment

Test date: 2026-12-26. Tested renderer: **Inkscape 1.4 (e7c3feb100, 2024-10-09)**, Linux x86-64, fontconfig with an isolated configuration containing only the two included Noto Naskh Arabic fonts. The included font package's redistribution terms are in `fonts/OFL-LICENSE.txt` (SIL Open Font License 1.1 for Noto fonts); the package notice also identifies licensing for unrelated packaging components.

The verification command `python3 verify.py --rerender` first checks the manifest, then uses Inkscape in a temporary directory to render the unmodified source, and compares raw PNG bytes with the preserved original. It does not install fonts system-wide, use a remote resource, or overwrite the original. The archived original and replay images are 1080 × 1560 (1,684,800 pixels), both 268,069 bytes, SHA-256 `edef30776fa2e37aec4063aa5940fffc04d7f6b6fdecf5e6d5684c01a860bddc`. The SVG is 2,349 bytes, SHA-256 `4e11956ac90d4362746731757afe2ff9639102b477a2d260c9af26af82a7a47a`.

On this test, with bundled fonts and the installed renderer build, the new PNG was exactly byte-identical. Full binary reproduction across different graphics libraries or renderer builds is not guaranteed. No historical timestamp, historical source authorship, or decision mechanism is established by rendering. Only the equality and integrity claims are reproducible from this archive.
