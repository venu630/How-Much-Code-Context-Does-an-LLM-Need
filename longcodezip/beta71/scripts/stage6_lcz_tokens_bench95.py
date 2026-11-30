#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
"""STAGE 6 (LongCodeZip vs TMEB, common-95) -- token reduction per (family, configuration) with each TARGET model's own counter
(mechanism of ablation_dataset_bench95/token_counts_v1; baseline = the frozen per-task <fam>_tokens of baseline_validation.csv). Two payloads:
visible (compressed visible program vs original masked.py) and prompt (complete model-facing prompt vs kit prompt). Checkpointed.
usage: stage6_lcz_tokens_bench95.py <family> [<family> ...]"""
import csv, hashlib, json, os, sys
from pathlib import Path
C = Path("<SERVER_ROOT>"); KIT = C / "common_solved_kit_bench95"; TC = C / "ablation_dataset_bench95/token_counts_v1"; NEW = C / "longcodezip_bench95_beta71_v1"; N = 95
FAMS = sys.argv[1:] or ["qwen", "claude", "gpt", "glm"]
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def load_env(path):
    for line in Path(path).read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1); os.environ.setdefault(k.strip().removeprefix("export ").strip(), v.strip().strip('"'))
def counter(fam):
    if fam in ("qwen", "glm"):
        cfg = json.loads((TC / "configs" / f"{fam}_tokenizer.json").read_text())
        from transformers import AutoTokenizer
        try: tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"], local_files_only=True)
        except Exception: tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"], local_files_only=True, cache_dir=os.path.expanduser("~/.cache/huggingface/hub"))
        return (lambda t: len(tok.encode(t, add_special_tokens=False))), cfg["mechanism"], cfg["identifier"] + "@" + cfg["revision"][:12]
    if fam == "claude":
        cfg = json.loads((TC / "configs/claude_token_counter.json").read_text()); load_env(cfg["credential_file"])
        import anthropic; an = anthropic.Anthropic(api_key=os.environ[cfg["credential_variable"]])
        return (lambda t: an.messages.count_tokens(model=cfg["model_identifier"], messages=[{"role": "user", "content": t}]).input_tokens), cfg["mechanism"], cfg["model_identifier"]
    if fam == "gpt":
        cfg = json.loads((TC / "configs/gpt_token_counter.json").read_text()); load_env(cfg["credential_file"])
        import openai; oa = openai.OpenAI()
        return (lambda t: oa.responses.input_tokens.count(model=cfg["model_identifier"], input=t).input_tokens), cfg["mechanism"], cfg["model_identifier"]
    raise ValueError(fam)
bv = {r["task_id"]: r for r in csv.DictReader((TC / "results/baseline_validation.csv").open())}; assert len(bv) == N
kit = {json.loads(l)["task_id"]: json.loads(l) for l in (KIT / "manifest_with_prompts.jsonl").read_text().splitlines() if l.strip()}
tids = sorted(kit); sel = list(csv.DictReader((NEW / "selection/lcz_configurations.csv").open()))
CK = NEW / "token_counts/lcz_token_checkpoint.jsonl"; CK.parent.mkdir(exist_ok=True); done = {}
for p in [CK] + sorted((NEW / "token_counts").glob("calib_token_checkpoint_*.jsonl")):
    if p.exists():
        for l in p.read_text().splitlines():
            if l.strip(): d = json.loads(l); done[(d["family"], d["payload"], d["sha256"])] = d["tokens"]
long_rows, agg = [], []
MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"
with CK.open("a", encoding="utf-8") as ck:
    for fam in FAMS:
        count, mech, ident = counter(fam); print("family", fam, "counter:", mech, ident, flush=True)
        def cnt(payload, text):
            k = (fam, payload, sha(text))
            if k in done: return done[k]
            n = count(text); assert isinstance(n, int) and n > 0, (k, n)
            ck.write(json.dumps(dict(family=fam, payload=payload, sha256=k[2], tokens=n)) + "\n"); ck.flush(); os.fsync(ck.fileno()); done[k] = n; return n
        base_vis = {t: int(bv[t][f"{fam}_tokens"]) for t in tids}
        base_prompt_text = {t: Path(kit[t]["final_prompt_path"]).read_text(encoding="utf-8") for t in tids}; base_prompt = {t: cnt("prompt", base_prompt_text[t]) for t in tids}
        repro = sum(1 for t in tids if cnt("visible", (KIT / "dataset/tasks" / t / "masked.py").read_text(encoding="utf-8")) == base_vis[t])
        print("  baseline visible recount reproduces frozen counts: %d/%d" % (repro, N), flush=True)
        if fam in ("qwen", "glm") and repro != N: raise SystemExit("tokenizer mechanism mismatch for %s" % fam)
        B_vis = sum(base_vis.values()); B_prompt = sum(base_prompt.values())
        for s in [r for r in sel if r["family"] == fam]:
            cfg = s["config"]; tv = tp = 0
            for t in tids:
                d = NEW / "datasets" / cfg / t
                v = cnt("visible", (d / "visible_code_compressed.py").read_text(encoding="utf-8")); p = cnt("prompt", (d / "prompt.txt").read_text(encoding="utf-8")); tv += v; tp += p
                long_rows.append(dict(family=fam, config=cfg, task_id=t, baseline_visible_tokens=base_vis[t], compressed_visible_tokens=v, baseline_prompt_tokens=base_prompt[t], compressed_prompt_tokens=p))
            agg.append(dict(family=fam, config=cfg, kind=s["kind"], requested_rate=float(s["requested_rate"]), budget_pp=s["budget_pp"], tmeb_measured_reduction=s["tmeb_measured_reduction"], counter=mech,
                            baseline_visible_tokens=B_vis, compressed_visible_tokens=tv, reduction_visible_pct=round(100.0 * (B_vis - tv) / B_vis, 4),
                            baseline_prompt_tokens=B_prompt, compressed_prompt_tokens=tp, reduction_prompt_pct=round(100.0 * (B_prompt - tp) / B_prompt, 4), baseline_visible_recount_reproduced=repro))
            print("  %-18s rate=%.4f visible %6d -> %6d (-%.3f%%)  prompt %6d -> %6d (-%.3f%%)" % (cfg, float(s["requested_rate"]), B_vis, tv, agg[-1]["reduction_visible_pct"], B_prompt, tp, agg[-1]["reduction_prompt_pct"]), flush=True)
(NEW / "results").mkdir(exist_ok=True)
mode = "a" if (NEW / "results/lcz_tokens_per_configuration.csv").exists() and len(FAMS) < 4 else "w"
def write(path, rows):
    exists = path.exists() and mode == "a"
    with path.open(mode, newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        if not exists: w.writeheader()
        w.writerows(rows)
write(NEW / "results/lcz_tokens_per_configuration.csv", agg); write(NEW / "results/lcz_tokens_long.csv", long_rows)
print("STAGE6 DONE", FAMS)
