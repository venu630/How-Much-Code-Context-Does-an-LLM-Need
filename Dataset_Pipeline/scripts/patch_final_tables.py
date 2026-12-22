from pathlib import Path
p = Path("<SERVER_ROOT>/benchmark_1212_v1/scripts/final_tables_596.py"); s = p.read_text()
old = '''    elif i.get("status") == "no_accepted_strategy":
        last = (s.get("rounds") or [{}])[-1]
'''
new = '''    elif i.get("status") == "no_accepted_strategy":
        last = (s.get("rounds") or [{}])[-1]
        ss = seed.get(p, {})
        if ss.get("status") == "error":
            d = ss.get("detail", "")
            funnel["rejected strategy: original program fails in the execution environment (fractions.gcd removed in Python 3.9)" if "gcd" in d else
                   "rejected strategy: original program fails in the execution environment (missing module)" if "ModuleNotFound" in d else
                   "rejected strategy: original program fails in the execution environment (other error)"] += 1
            continue
'''
assert old in s; s = s.replace(old, new)
old = '''        vk[k] = sum(1 for r in have if (r.get("verdict_at_k") or {}).get(str(k), r.get("verdict_at_k", {}).get(k)) is True)
'''
new = '''        vk[k] = sum(1 for r in have if ((r.get("verdict_at_k") or {}).get(str(k)) is True) or ((r.get("verdict_at_k") or {}).get(str(k)) is None and k >= (r.get("n_inputs") or 200) and r.get("correct")))
'''
assert old in s; s = s.replace(old, new)
s = s.replace('''    if not r: return "none"''', '''    if not r: return "syntax error (no runnable variant)"''')
old = '''    "strategy_rounds_bench": dict(collections.Counter(len(strat[p].get("rounds", [])) for p in bench))}'''
new = '''    "strategy_rounds_bench": dict(collections.Counter(len(strat[p].get("rounds", [])) for p in bench)),
    "kept_lt200": sorted([(p, inputs[p]["kept"], inputs[p]["drawn"]) for p in bench if inputs[p]["kept"] < 200], key=lambda x: x[1])}'''
assert old in s; s = s.replace(old, new)
p.write_text(s); print("patched")
