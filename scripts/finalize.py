"""Write a SHA-256 manifest and a deterministic handoff archive."""

from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS.txt"
ARCHIVE = ROOT.parent / "Muon-Convergence-Mathematical-Audit-v1.0.0.zip"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    files = sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and p != MANIFEST and "__pycache__" not in p.parts
    )
    MANIFEST.write_text(
        "".join(f"{sha256(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in files),
        encoding="utf-8",
    )

    fixed_time = (2026, 12, 3, 0, 0, 0)
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
            info = zipfile.ZipInfo(
                f"Muon-Convergence-Mathematical-Audit-v1.0.0/{path.relative_to(ROOT).as_posix()}",
                date_time=fixed_time,
            )
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            zf.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    archive_hash = sha256(ARCHIVE)
    sidecar = ARCHIVE.with_suffix(ARCHIVE.suffix + ".sha256")
    sidecar.write_text(f"{archive_hash}  {ARCHIVE.name}\n", encoding="utf-8")
    print(f"Manifest: {MANIFEST}")
    print(f"Archive:  {ARCHIVE}")
    print(f"SHA-256:  {archive_hash}")


if __name__ == "__main__":
    main()
