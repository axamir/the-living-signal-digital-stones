# Digital Stone 001 — OpenTimestamps verification
**Case:** LS-OBS-2026-12-25-01  
**Release:** The Living Signal — Digital Stone 001 RC1 (frozen, unpublished at verification)  
**Checked:** 2026-12-26, approximately 15:10 UTC (18:40 IRST)

## Result: Bitcoin block attestation verified against two public explorer headers

| Evidence | Value |
|---|---|
| Exact target | The-Living-Signal-Digital-Stone-001-RC1.zip |
| Target bytes | 707,867 |
| Target SHA-256 | `947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b` |
| Original pending proof SHA-256 (unchanged) | `bd50b371bd10b5a8c36b8cb3580cfd9cc85ebae8cbc5e0acc221765e264f64ff` |
| Upgraded detached proof SHA-256 | `ffe3ee467381688d12440298563aa07b28bc6ab070b052617a1ee847189f7b7a` |
| Bitcoin height | 981689 |
| Block hash | `000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab` |
| Block header timestamp (UTC) | 2026-12-26 13:32:07 UTC |
| Block header timestamp (Iran) | 2026-12-26 17:02:07 IRST |
| Calendar-reported transaction (also decoded in proof) | `3faaa723a4508106b7f31018ed71bc087bbca23254c98ae6b0946202d308b0ae` |
| Merkle root | `49492b528f18c20db8c4419dcea762b1e05003eb239a5e910dfd4d92e1f9b0a9` |
| Observed chain tip on both explorers | 981696 (8 confirmations including the anchor block) |

## Verification procedure
1. Verified exact frozen ZIP and original pending proof hashes. Made working copies; originals remain unchanged.
2. Official OpenTimestamps client v0.8.0, `ots --no-cache upgrade <working receipt>`: returned “Success! Timestamp complete”. One calendar produced a Bitcoin block attestation; the other two pending attestations remain in the proof.
3. Decoded the upgraded proof using the official OpenTimestamps library v0.5.0. Recomputed SHA-256 of the original ZIP and matched the detached proof's file digest.
4. Queried block height, serialized block header, block details and chain tip from both Blockstream and mempool.space public APIs. Their results matched.
5. Independently double-SHA256-hashed the serialized 80-byte header and matched the displayed block hash. Checked its difficulty target encoded by header bits `0x17021709`. Decoded the proof's attestation and verified its calculated Merkle root against that header using the official library's `verify_against_blockheader` function. All checks passed.
6. A local Bitcoin Core node was unavailable, so this is **public-explorer-backed header verification**, not full-node independent chain validation. Two matching explorer responses do not guarantee independent infrastructure.

Raw serialized header (hex):
```
00207b22b6db2a839cd4c01901f0b21172b8dae3279bfe7d5bea01000000000000000000a9b0f9e1924dfd0d915e9a23eb0350e0b162a7ce9d41c4b80dc2188f522b4949d7c12f6b09170217a2989746
```

Sources:
- https://blockstream.info/api/block-height/981689
- https://blockstream.info/api/block/000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab/header
- https://blockstream.info/api/blocks/tip/height
- https://mempool.space/api/block-height/981689
- https://mempool.space/api/block/000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab/header
- https://mempool.space/api/blocks/tip/height

## How to reproduce
Keep the upgraded detached proof beside the unchanged exact ZIP, with the filename `The-Living-Signal-Digital-Stone-001-RC1.zip.ots`. Check the ZIP SHA-256. On a machine with a fully synchronized Bitcoin node and the official OpenTimestamps client, run:
```sh
ots info The-Living-Signal-Digital-Stone-001-RC1.zip.ots
ots verify The-Living-Signal-Digital-Stone-001-RC1.zip.ots
```
A local full node provides a stronger independent chain verification than the method used here.

## Claim boundary
The attestation commits to the exact release bytes no later than inclusion in the verified Bitcoin block (subject to Bitcoin's security assumptions). The block header timestamp is a miner-provided timestamp, not a certified exact wall-clock time. The receipt does **not** establish the historical time of the December 25 event, prove who created the underlying artifacts, certify the narrative, independently authenticate the provider's logs, or establish agency, consciousness, intention, or novelty. The original pending proof, archive and preservation bag remain unchanged; this upgraded proof is a separate companion. No publication or DOI has been performed.
