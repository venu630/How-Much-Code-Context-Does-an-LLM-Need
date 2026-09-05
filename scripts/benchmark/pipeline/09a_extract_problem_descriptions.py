#!/usr/bin/env python3
"""
Stage 9a: extract CodeNet problem descriptions for the selected problems.

Project_CodeNet.tar.gz contains problem_descriptions/<problem_id>.html. These
describe the PROBLEM (input format, constraints, output format) and say nothing
about any particular solution, let alone the masked region.

Leakage position: this material is used ONLY by the Stage 9 test-input generator,
which is allowed to see original.py anyway. It is NEVER shown to a benchmarked
completion model, and it is NOT used by the Stage 13 description generator (which
sees only masked.py and finalised test I/O). Consulting the real input format is
exactly what a human writing test inputs would do.

Read-only: the corpus tarball. Writes only under dataset/.
"""
from __future__ import annotations

import html
import json
import re
import sys
import tarfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

BASE = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
TARBALL = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
DS = BASE / "dataset"
MAN = DS / "intermediate_manifests"
OUT = DS / "data" / "problem_descriptions" / "stage09a_problem_descriptions.jsonl"

TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"[ \t]+")
NL_RE = re.compile(r"\n{3,}")
MAX_CHARS = 6000


def html_to_text(raw: str) -> str:
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)</(p|div|tr|li|h[1-6]|pre|table)>", "\n", s)
    s = TAG_RE.sub(" ", s)
    s = html.unescape(s)
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = WS_RE.sub(" ", s)
    s = "\n".join(ln.strip() for ln in s.split("\n"))
    s = NL_RE.sub("\n\n", s).strip()
    return s


def main() -> None:
    start = time.time()
    wanted = set()
    with (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8") as f:
        for line in f:
            wanted.add(json.loads(line)["problem_id"])
    print(f"[info] problems wanted: {len(wanted):,}", flush=True)

    found = 0
    empty = 0
    scanned = 0
    lang_hint = {"ja": 0, "en": 0}

    with VerifiedJsonlWriter(OUT, "stage09a_problem_descriptions") as out:
        with tarfile.open(TARBALL, "r|gz") as tar:
            for member in tar:
                if not member.isfile():
                    continue
                name = member.name
                if not name.startswith("Project_CodeNet/problem_descriptions/"):
                    continue
                if not name.endswith(".html"):
                    continue
                scanned += 1
                pid = Path(name).stem
                if pid not in wanted:
                    continue
                ex = tar.extractfile(member)
                if ex is None:
                    continue
                raw = ex.read().decode("utf-8", errors="replace")
                text = html_to_text(raw)
                if not text:
                    empty += 1
                    continue
                if re.search(r"[぀-ヿ一-龯]", text):
                    lang_hint["ja"] += 1
                else:
                    lang_hint["en"] += 1
                found += 1
                out.write({"problem_id": pid,
                           "description_chars": len(text),
                           "description_text": text[:MAX_CHARS],
                           "truncated": len(text) > MAX_CHARS})
                if found % 200 == 0:
                    print(f"[progress] {found:,}/{len(wanted):,} "
                          f"({time.time()-start:.0f}s)", flush=True)
        checks = out.checks

    rep = {
        "stage": "9a",
        "problems_wanted": len(wanted),
        "descriptions_found": found,
        "descriptions_missing": len(wanted) - found,
        "empty_after_html_strip": empty,
        "description_html_members_scanned": scanned,
        "language_hint": lang_hint,
        "max_chars_kept": MAX_CHARS,
        "usage": "Stage 9 test-input generation ONLY. Never shown to a benchmarked "
                 "completion model. Not used by Stage 13 description generation.",
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
        "output": str(OUT),
    }
    write_text_verified(DS / "reports" / "stage09a_problem_descriptions.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
