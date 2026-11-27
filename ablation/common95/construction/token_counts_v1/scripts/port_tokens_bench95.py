#!/usr/bin/env python3
"""Re-root the final91 token-count pipeline (token_counts_v1: scripts + configs) onto ablation_dataset_bench95.
Mechanical substitutions only: paths, final91 -> bench95, 91 -> 95, 1001 -> 1045, 4004 -> 4180, 364 -> 380 baseline
measurements, count_tokens_91_programs.py -> count_tokens_95_programs.py."""
import difflib, hashlib, json, re, shutil
from pathlib import Path
CCR = Path("<SERVER_ROOT>")
SRC = CCR / "ablation_dataset_final91" / "token_counts_v1"; DST = CCR / "ablation_dataset_bench95" / "token_counts_v1"
LITERAL = [(str(CCR / "ablation_dataset_final91"), str(CCR / "ablation_dataset_bench95")), (str(CCR / "common_solved_kit_final91"), str(CCR / "common_solved_kit_bench95")),
           ("count_tokens_91_programs.py", "count_tokens_95_programs.py"), ("count_tokens_91_programs", "count_tokens_95_programs"), ("final91", "bench95"), ("4,004", "4,180"), ("5,005", "5,225"), ("10,010", "10,450")]
REGEX = [(re.compile(r"\b91\b"), "95"), (re.compile(r"\b1001\b"), "1045"), (re.compile(r"\b4004\b"), "4180"), (re.compile(r"\b364\b"), "380")]
def substitute(text):
    counts = {}
    for old, new in LITERAL:
        n = text.count(old)
        if n: counts[old] = n; text = text.replace(old, new)
    for rx, new in REGEX:
        n = len(rx.findall(text))
        if n: counts[rx.pattern] = n; text = rx.sub(new, text)
    return text, counts
def main():
    if DST.exists(): raise SystemExit(f"refusing to overwrite {DST}")
    for d in ("scripts", "configs", "results", "reports", "audits", "logs"): (DST / d).mkdir(parents=True)
    log = {"source": str(SRC), "files": []}
    hdr = "# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/{sub}/{name} onto the 95-task bench95 ablation by port_tokens_bench95.py; mechanical substitutions only.\n"
    for sub in ("scripts", "configs"):
        for src in sorted((SRC / sub).iterdir()):
            if src.is_dir() or src.suffix not in (".py", ".sh", ".json") or src.name.startswith("port_"): continue
            original = src.read_text(encoding="utf-8"); text, counts = substitute(original); name = src.name.replace("final91", "bench95")
            if src.suffix != ".json":
                lines = text.split("\n"); at = 1 if lines[0].startswith("#!") else 0; lines.insert(at, hdr.format(sub=sub, name=src.name).rstrip("\n")); text = "\n".join(lines)
            else:
                json.loads(text)
            (DST / sub / name).write_text(text, encoding="utf-8")
            if src.suffix == ".sh": (DST / sub / name).chmod(0o755)
            (DST / sub / f"{name}.port.diff").write_text("\n".join(difflib.unified_diff(original.splitlines(), text.splitlines(), fromfile=str(src), tofile=str(DST / sub / name), lineterm="", n=0)) + "\n", encoding="utf-8")
            log["files"].append({"source": f"{sub}/{src.name}", "ported": f"{sub}/{name}", "substitutions": counts}); print(f"{sub}/{src.name:<44} -> {name:<44} {counts}")
    (DST / "PORT_LOG.json").write_text(json.dumps(log, indent=2) + "\n"); shutil.copy(__file__, DST / "scripts/port_tokens_bench95.py")
if __name__ == "__main__": main()
