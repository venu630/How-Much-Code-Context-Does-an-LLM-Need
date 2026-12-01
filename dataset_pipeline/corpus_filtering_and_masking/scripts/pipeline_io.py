#!/usr/bin/env python3
"""
Shared verified-write helper for the benchmark pipeline.

The NFS-backed the project disk silently dropped a 1 MiB buffered block during Stage 1
(zero-filled hole, 1,549 records lost, no error raised). Every large artifact is
therefore staged on local disk, fsynced, fully verified, published, and verified
again by sha256. Publication is refused on any mismatch.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
from pathlib import Path

STAGING_ROOT = Path("/tmp/paperA_staging")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def count_nul_bytes(path: Path) -> int:
    n = 0
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            n += chunk.count(b"\x00")
    return n


def verify_jsonl(path: Path, expected_rows: int, label: str) -> dict:
    """Every line must parse as JSON, count must match, and no NUL bytes."""
    nul = count_nul_bytes(path)
    rows = 0
    bad = 0
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            rows += 1
            try:
                json.loads(line)
            except Exception:  # noqa: BLE001
                bad += 1
    ok = (nul == 0 and bad == 0 and rows == expected_rows)
    res = {
        "label": label,
        "path": str(path),
        "rows_written": rows,
        "rows_expected": expected_rows,
        "unparseable_lines": bad,
        "nul_bytes": nul,
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
        "integrity_ok": ok,
    }
    print(f"[verify:{label}] rows={rows:,}/{expected_rows:,} bad={bad} "
          f"nul={nul} ok={ok}", flush=True)
    return res


class VerifiedJsonlWriter:
    """Write JSONL to local staging, then publish to the final (NFS) path."""

    def __init__(self, final_path: Path, label: str):
        self.final_path = Path(final_path)
        self.label = label
        STAGING_ROOT.mkdir(parents=True, exist_ok=True)
        self.staged_path = STAGING_ROOT / f"{label}__{self.final_path.name}"
        self.rows = 0
        self._f = None
        self.checks: list[dict] = []

    def __enter__(self):
        self._f = self.staged_path.open("w", encoding="utf-8")
        return self

    def write(self, obj) -> None:
        self._f.write(json.dumps(obj, ensure_ascii=False) + "\n")
        self.rows += 1

    def __exit__(self, exc_type, exc, tb):
        self._f.flush()
        os.fsync(self._f.fileno())
        self._f.close()
        if exc_type is not None:
            return False
        staged = verify_jsonl(self.staged_path, self.rows, f"staged_{self.label}")
        self.checks.append(staged)
        if not staged["integrity_ok"]:
            raise SystemExit(f"STAGED {self.label} FAILED INTEGRITY - refusing to publish")

        self.final_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(self.staged_path, self.final_path)
        with self.final_path.open("rb") as fh:
            os.fsync(fh.fileno())
        published = verify_jsonl(self.final_path, self.rows, f"published_{self.label}")
        self.checks.append(published)
        if not published["integrity_ok"]:
            raise SystemExit(f"PUBLISHED {self.label} FAILED INTEGRITY")
        if staged["sha256"] != published["sha256"]:
            raise SystemExit(f"SHA256 MISMATCH staged vs published for {self.label}")
        self.staged_path.unlink()
        return False


def write_text_verified(final_path: Path, text: str) -> str:
    """Publish a small text/JSON artifact with a read-back sha256 comparison."""
    final_path = Path(final_path)
    final_path.parent.mkdir(parents=True, exist_ok=True)
    STAGING_ROOT.mkdir(parents=True, exist_ok=True)
    staged = STAGING_ROOT / f"txt__{final_path.name}"
    with staged.open("w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    digest = sha256_file(staged)
    shutil.copyfile(staged, final_path)
    if sha256_file(final_path) != digest:
        raise SystemExit(f"TEXT PUBLISH SHA256 MISMATCH: {final_path}")
    staged.unlink()
    return digest
