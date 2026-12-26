#!/usr/bin/env python3
"""Offline integrity and scoped hygiene gate, not evidence authentication."""
import argparse
import hashlib
import json
import re
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
PINNED_001 = {
    "The-Living-Signal-Digital-Stone-001-RC1.zip": (707867, "947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b"),
    "The-Living-Signal-Digital-Stone-001-RC1.zip.sha256": (110, "c5e2858f9829ec4982675fafb5266b6386d695597452fc18ac2b0e1ed00b402b"),
    "The-Living-Signal-Digital-Stone-001-RC1.zip.ots": (1600, "ffe3ee467381688d12440298563aa07b28bc6ab070b052617a1ee847189f7b7a"),
    "Digital-Stone-001-Timestamp-Verification-2026-12-26.md": (4369, "984a5108d671d1e8b4c541d10622f9db294df799b3b34cc4a99ce28fdbb4f321"),
    "Digital-Stone-001-Independent-Verification-v1.zip": (12273, "1e882c34ee9c2a94991e2ccab8b4c5a5c6dc2cfa6f93086851652fc13868bdc6"),
}
HEX64 = re.compile(r"[a-f0-9]{64}\Z")
TEXT_EXT = {".md", ".txt", ".json", ".html", ".js", ".css", ".svg", ".py", ".cff", ".csv", ".xml", ".yml", ".yaml"}
# Pattern screening complements, but never replaces, review and consent.
PATTERNS = [
    ("private conversation/source ID", re.compile(r"(?:libfile|Sentinel|TaskItem|TaskTopic)_[A-Za-z0-9_~.-]{15,}")),
    ("local/private filesystem path", re.compile(r"/(?:workspace/scratch|Users/x/(?:Desktop|Documents)|agent_notes|home/agent/\.codex)(?:/|\b)")),
    ("credential-shaped literal", re.compile(r"(?:gh[pousr]_|github_pat_|sk-proj-|sk-live-)[A-Za-z0-9_-]{20,}")),
    ("private-key header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----")),
]


class Failure(RuntimeError):
    pass


def require(test, label):
    if not test:
        raise Failure(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def valid_name(name):
    p = PurePosixPath(name)
    return bool(name and not p.is_absolute() and p.parts
                and all(x not in {".", ".."} for x in p.parts)
                and "\\" not in name and "\x00" not in name and p.as_posix() == name)


def scoped_path(name):
    require(isinstance(name, str) and valid_name(name), "Unsafe registry path")
    path = ROOT / name
    require(path.resolve().is_relative_to(ROOT) and not path.is_symlink(), f"Unsafe path: {name}")
    require(path.is_file(), f"Missing file: {name}")
    return path


def hygiene_text(raw, name):
    if Path(name).suffix.lower() not in TEXT_EXT or name == "verification/check_release.py":
        return
    text = raw.decode("utf-8")
    for label, pattern in PATTERNS:
        require(pattern.search(text) is None, f"{label} detected in {name}; review required")


def hygiene_name(name):
    for part in PurePosixPath(name).parts:
        low = part.lower()
        require(low not in {"private", ".env", ".ds_store", "__pycache__"} and not low.startswith(".env.")
                and "private." not in low and "-private" not in low and not low.endswith((".pem", ".p12", ".pfx")),
                f"Private or generated material name: {name}")


def open_manifest_archive(path):
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        require(len(infos) <= 200, f"Archive entry cap exceeded: {path.name}")
        require(sum(x.file_size for x in infos) <= 50_000_000, f"Archive size cap exceeded: {path.name}")
        names = [x.filename for x in infos]
        require(len(names) == len(set(names)), f"Duplicate archive entries: {path.name}")
        for x in infos:
            require(valid_name(x.filename) and not x.is_dir() and not stat.S_ISLNK(x.external_attr >> 16),
                    f"Unsafe archive member: {x.filename}")
            hygiene_name(x.filename)
        require(z.testzip() is None, f"Archive CRC failure: {path.name}")
        payload = {n: z.read(n) for n in names}
    require("SHA256SUMS.txt" in payload, f"Manifest missing: {path.name}")
    seen = {}
    for line in payload["SHA256SUMS.txt"].decode("utf-8").splitlines():
        h, n = line.split("  ", 1)
        require(HEX64.fullmatch(h) and valid_name(n) and n not in seen, f"Bad manifest entry: {path.name}")
        seen[n] = h
    require(set(seen) == set(payload) - {"SHA256SUMS.txt"}, f"Incomplete manifest: {path.name}")
    for n, h in seen.items():
        require(sha(payload[n]) == h, f"Archive member mismatch: {path.name}:{n}")
        hygiene_text(payload[n], f"{path.name}:{n}")
    print(f"PASS archive manifest: {path.name} ({len(seen)} payload files)")
    return payload


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--negative-control", action="store_true", help="append one byte in memory and confirm a mismatch")
    ap.add_argument("--site", action="store_true", help="require exact Pages download copies")
    args = ap.parse_args()
    try:
        registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
        require(registry["schema_version"] == "1.0", "Unsupported schema")
        records = registry["records"]
        require(isinstance(records, list) and records, "No records")
        stones, cases = set(), set()
        for record in records:
            number, case = record["stone"], record["case"]
            require(re.fullmatch(r"[0-9]{3,}", number) and number not in stones, "Invalid/duplicate Stone number")
            require(re.fullmatch(r"LS-OBS-[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{2,}", case) and case not in cases, "Invalid/duplicate case ID")
            stones.add(number)
            cases.add(case)
            release = record["release"]
            require(release["status"] in {"frozen_local_candidate", "published"}, f"Invalid release state: {number}")
            if release["status"] == "frozen_local_candidate":
                require(all(release.get(k) is None for k in ("publication_date", "doi", "swhid", "cid")),
                        "Unexpected identifier in local candidate")
                require(release.get("rights_status") == "pending_explicit_approval", "Rights status inconsistent")
            entries = release["files"]
            by_name = {v["name"]: v for v in entries}
            require(len(by_name) == len(entries), f"Duplicate release name: {number}")
            if number == "001":
                require({n: (v["bytes"], v["sha256"]) for n, v in by_name.items()} == PINNED_001,
                        "Stone 001 registry differs from frozen pinned release")
            release_dir = ROOT / "stones" / number / "release"
            require(release_dir.is_dir() and not release_dir.is_symlink(), "Missing/unsafe release dir")
            require(all(x.is_file() and not x.is_symlink() for x in release_dir.iterdir()), "Unexpected node in release")
            require({x.name for x in release_dir.iterdir()} == set(by_name), f"Wrong release inventory: {number}")
            archives, roles = {}, {}
            for entry in entries:
                name, path, size, digest, role = (entry[k] for k in ("name", "path", "bytes", "sha256", "role"))
                require(valid_name(name) and len(PurePosixPath(name).parts) == 1 and path == f"stones/{number}/release/{name}",
                        "Release filename/path mismatch")
                require(HEX64.fullmatch(digest) and isinstance(size, int) and size > 0, "Invalid hash/size")
                actual = scoped_path(path)
                raw = actual.read_bytes()
                require(len(raw) == size and sha(raw) == digest, f"Frozen file mismatch: {name}")
                hygiene_name(path)
                hygiene_text(raw, path)
                require(role not in roles, f"Duplicate release file role: {role}")
                roles[role] = (actual, raw, digest)
                if actual.suffix == ".zip":
                    archives[path] = open_manifest_archive(actual)
                if args.site or (ROOT / "docs" / "downloads" / name).exists():
                    require(scoped_path(f"docs/downloads/{name}").read_bytes() == raw, f"Site copy differs: {name}")
                print(f"PASS candidate hash: {name} ({size} bytes)")
            for role in ("frozen_archive", "detached_sha256", "upgraded_timestamp_proof", "timestamp_verification_report", "verification_companion"):
                require(role in roles, f"Missing file role: {role}")
            archive, blob, digest = roles["frozen_archive"]
            checksum, checkbytes, _ = roles["detached_sha256"]
            proof, _, _ = roles["upgraded_timestamp_proof"]
            require(checksum.name == archive.name + ".sha256" and proof.name == archive.name + ".ots", "Detached filename mismatch")
            require(checkbytes.decode("utf-8").split() == [digest, archive.name], "Detached archive hash mismatch")
            if number == "001":
                arc = archives[archive.relative_to(ROOT).as_posix()]
                art = record["artifact"]
                for n, h, sz in [
                    ("Recovered-Design-Source.svg", art["source_sha256"], art["source_bytes"]),
                    ("Winter-Pause.png", art["png_sha256"], art["png_bytes"]),
                    ("Design-Re-render-2026-12-26.png", art["png_sha256"], art["png_bytes"]),
                ]:
                    require(len(arc[n]) == sz and sha(arc[n]) == h, f"Artifact registry mismatch: {n}")
                require(arc["Winter-Pause.png"] == arc["Design-Re-render-2026-12-26.png"], "Archived original and replay differ")
            for cp in record["browseable_copies"]:
                dest = scoped_path(cp["path"])
                require(cp["path"].startswith((f"stones/{number}/source/", f"stones/{number}/review/")), "Copy outside record scope")
                require(cp["archive"] in archives and cp["member"] in archives[cp["archive"]], "Invalid copy source")
                raw = dest.read_bytes()
                require(len(raw) == cp["bytes"] and sha(raw) == cp["sha256"]
                        and raw == archives[cp["archive"]][cp["member"]], f"Browseable source differs: {cp['path']}")
            print(f"PASS selected source/companion copies: {len(record['browseable_copies'])}")
            if args.negative_control:
                require(sha(blob + b"\x00") != digest, "Negative control failed")
                print("PASS negative control: one extra byte detected in memory, original unchanged")
            if args.site:
                scoped_path(record["page_path"])
        if args.site:
            site_dir = ROOT / "docs" / "downloads"
            expected = {f["name"] for rec in records for f in rec["release"]["files"]}
            require({x.name for x in site_dir.iterdir()} == expected, "Wrong site download inventory")
            print("PASS exact Pages download inventory")
        count = 0
        for path in ROOT.rglob("*"):
            rel = path.relative_to(ROOT).as_posix()
            if rel == ".git" or rel.startswith(".git/"):
                continue
            require(not path.is_symlink(), f"Unreviewed symlink: {rel}")
            hygiene_name(rel)
            if path.is_file():
                if path.suffix.lower() in TEXT_EXT:
                    hygiene_text(path.read_bytes(), rel)
                count += 1
        print(f"PASS scoped hygiene scan ({count} files); manual privacy and rights approval remains mandatory")
        print("PASS offline integrity gate; not proof of causality, provider identity, consciousness, licensing, or blockchain chain validation.")
        return 0
    except (Failure, OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as err:
        print(f"FAIL: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
