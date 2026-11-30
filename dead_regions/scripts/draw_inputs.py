#!/usr/bin/env python3
"""Draw inputs from an accepted generator module (run under venv_tr, which has hypothesis).
Usage: python draw_inputs.py <strategy.py> <n_draw> <seed> <out.json>
Writes {"examples": [...], "drawn": [...], "error": str|None}. Same draw() as benchmark_1212_v1/scripts/validate_strategy.py."""
import importlib.util, json, sys
from pathlib import Path

def load_module(path):
    spec = importlib.util.spec_from_file_location("strategy_mod", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def draw(strategy, n, seed):
    from hypothesis import given, settings, HealthCheck, Phase, seed as hseed
    out = []
    @hseed(seed)
    @settings(max_examples=n, database=None, deadline=None, phases=[Phase.generate],
              suppress_health_check=list(HealthCheck), derandomize=False)
    @given(strategy)
    def collect(x): out.append(x)
    collect()
    return out

def main():
    spath, n, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    res = {"examples": [], "drawn": [], "error": None}
    try:
        m = load_module(spath)
        ex = getattr(m, "EXAMPLES", None) or []
        res["examples"] = [e for e in ex if isinstance(e, str)]
        res["drawn"] = [d for d in draw(m.inputs(), n, seed) if isinstance(d, str)]
    except BaseException as e:  # noqa
        res["error"] = f"{type(e).__name__}: {str(e)[:500]}"
    Path(out).write_text(json.dumps(res))

if __name__ == "__main__":
    main()
