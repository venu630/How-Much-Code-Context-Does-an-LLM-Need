#!/usr/bin/env python3
"""
benchmark_1212 step 1: extract the official CodeNet problem statements for the
1,212 one-source-per-problem programs (Stage 3), untruncated, with a title.
Same html_to_text / title logic as scripts/baseline_final454/49_extract_codenet_statements_final454.py,
but keyed on intermediate_manifests/stage03_primary_sources.jsonl and without MAX_CHARS.
Read-only: the corpus tarball. Writes only under benchmark_1212_v1/.
"""
from __future__ import annotations
import hashlib, html, json, re, sys, tarfile, time
from pathlib import Path

BASE = Path("<SERVER_ROOT>")
TARBALL = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
MANIFEST = BASE / "dataset" / "intermediate_manifests" / "stage03_primary_sources.jsonl"
ROOT = BASE / "benchmark_1212_v1"
OUT = ROOT / "statements" / "codenet_statements_1212.jsonl"
REPORT = ROOT / "statements" / "codenet_statements_1212_report.json"

TAG_RE = re.compile(r"<[^>]+>"); WS_RE = re.compile(r"[ \t]+"); NL_RE = re.compile(r"\n{3,}")
H1_RE = re.compile(r"(?is)<h1[^>]*>(.*?)</h1>"); TITLE_RE = re.compile(r"(?is)<title[^>]*>(.*?)</title>")
JA_RE = re.compile(r"[぀-ヿ一-龯]")

def html_to_text(raw: str) -> str:
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)</(p|div|tr|li|h[1-6]|pre|table)>", "\n", s)
    s = TAG_RE.sub(" ", s); s = html.unescape(s)
    s = s.replace("\r\n", "\n").replace("\r", "\n"); s = WS_RE.sub(" ", s)
    s = "\n".join(ln.strip() for ln in s.split("\n")); s = NL_RE.sub("\n\n", s).strip()
    return s

def extract_title(raw: str):
    for regex, source in ((H1_RE, "h1"), (TITLE_RE, "title_tag")):
        m = regex.search(raw)
        if m:
            t = html_to_text(m.group(1)).replace("\n", " ").strip()
            if t: return t, source
    return None, None

def main():
    start = time.time()
    wanted = {}
    with MANIFEST.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line); wanted[r["problem_id"]] = r["source_id"]
    assert len(wanted) == 1212, len(wanted)
    print(f"[info] problems wanted: {len(wanted):,}", flush=True)
    rows, scanned = {}, 0
    with tarfile.open(TARBALL, "r|gz") as tar:
        for member in tar:
            if not member.isfile(): continue
            name = member.name
            if not name.startswith("Project_CodeNet/problem_descriptions/") or not name.endswith(".html"): continue
            scanned += 1
            pid = Path(name).stem
            if pid not in wanted: continue
            ex = tar.extractfile(member)
            if ex is None: continue
            raw = ex.read().decode("utf-8", errors="replace")
            text = html_to_text(raw); title, tsrc = extract_title(raw)
            ja_chars = len(JA_RE.findall(text))
            rows[pid] = {
                "problem_id": pid, "source_id": wanted[pid], "source_member": name,
                "html_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
                "title": title if title else pid, "title_source": tsrc or "problem_id_fallback",
                "statement_text": text, "statement_chars": len(text),
                "ja_chars": ja_chars, "ja_ratio": round(ja_chars / max(1, len(text)), 4),
                "language_hint": "ja" if ja_chars > 0 else "en", "truncated": False,
            }
            if len(rows) % 100 == 0:
                print(f"[progress] {len(rows):,}/{len(wanted):,} ({time.time()-start:.0f}s)", flush=True)
            if len(rows) == len(wanted): break
    missing = sorted(set(wanted) - set(rows))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for pid in sorted(rows): f.write(json.dumps(rows[pid], ensure_ascii=False) + "\n")
    chars = sorted(r["statement_chars"] for r in rows.values())
    rep = {
        "step": "benchmark_1212 statements extraction", "manifest": str(MANIFEST), "tarball": str(TARBALL),
        "problems_wanted": len(wanted), "statements_found": len(rows), "missing_problem_ids": missing,
        "empty_statements": sum(1 for r in rows.values() if not r["statement_text"]),
        "description_html_members_scanned": scanned,
        "language_hint": {k: sum(1 for r in rows.values() if r["language_hint"] == k) for k in ("ja", "en")},
        "ja_ratio_bins": {"0": sum(1 for r in rows.values() if r["ja_ratio"] == 0),
                          "(0,0.05]": sum(1 for r in rows.values() if 0 < r["ja_ratio"] <= 0.05),
                          "(0.05,0.3]": sum(1 for r in rows.values() if 0.05 < r["ja_ratio"] <= 0.3),
                          ">0.3": sum(1 for r in rows.values() if r["ja_ratio"] > 0.3)},
        "title_source": {s: sum(1 for r in rows.values() if r["title_source"] == s) for s in ("h1", "title_tag", "problem_id_fallback")},
        "statement_chars": {"min": chars[0], "median": chars[len(chars)//2], "max": chars[-1],
                            "over_6000": sum(1 for c in chars if c > 6000)},
        "output": str(OUT), "output_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
        "elapsed_s": round(time.time() - start, 1),
    }
    REPORT.write_text(json.dumps(rep, indent=2, ensure_ascii=False))
    print(json.dumps(rep, indent=2, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
