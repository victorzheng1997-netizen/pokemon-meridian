"""Materialize project sources while protecting edits made inside Porymap."""

from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def matches_engine_head(engine, relative, digest):
    result = subprocess.run(
        ["git", "-C", str(engine), "show", f"HEAD:{relative}"],
        capture_output=True,
    )
    if result.returncode != 0:
        return False
    if sha256(result.stdout).hexdigest() == digest:
        return True
    # Files checked out with line-ending conversion (the engine's .pal files are
    # eol=crlf) differ byte for byte from the stored blob, so ask git instead.
    clean = subprocess.run(
        ["git", "-C", str(engine), "diff", "--quiet", "HEAD", "--", relative],
    )
    return clean.returncode == 0


def main():
    root, engine = map(Path, sys.argv[1:3])
    mirror = root / "game"
    manifest = engine.parent / "content-hashes.json"
    previous = json.loads(manifest.read_text()) if manifest.exists() else {}
    current = {}
    copies = []
    for source in sorted(mirror.rglob("*")):
        if not source.is_file():
            continue
        relative = str(source.relative_to(mirror))
        dest = engine / relative
        source_hash = file_hash(source)
        current[relative] = source_hash
        if dest.exists():
            dest_hash = file_hash(dest)
            if dest_hash == source_hash:
                continue
            known_hash = previous.get(relative)
            # The first overlay of a tracked engine file can replace its pristine
            # version. Once mirrored, only the last synced version is safe.
            if dest_hash != known_hash and (
                known_hash is not None or not matches_engine_head(engine, relative, dest_hash)
            ):
                sys.exit(f"Unmerged editor changes in {dest}. Copy those changes into {source} before building.")
        copies.append((source, dest))

    for source, dest in copies:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(source.read_bytes())

    manifest.write_text(json.dumps(current, indent=2) + "\n")


if __name__ == "__main__":
    main()
