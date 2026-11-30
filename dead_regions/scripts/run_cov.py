#!/usr/bin/env python3
"""Run a Python program on stdin and report every line of that file that executed.
Usage: python run_cov.py <program.py>   (stdin = program input)
stdout: program output (discarded by the caller); last stderr line: '@@COV {json}' with
  {"lines": [..sorted executed line numbers..], "exit": "ok|systemexit[:code]|exception:<Type>"}
Same mechanics as benchmark_1212_v1/scripts/run_traced.py (sys.settrace restricted to the program file), but all lines are recorded."""
import json, os, runpy, sys

def main():
    prog = sys.argv[1]; prog_abs = os.path.abspath(prog); hit = set()
    def local_tracer(frame, event, arg):
        if event == "line": hit.add(frame.f_lineno)
        return local_tracer
    def global_tracer(frame, event, arg):
        if event == "call" and frame.f_code.co_filename == prog_abs: return local_tracer
        return None
    status = "ok"; sys.argv = [prog]
    sys.settrace(global_tracer)
    try:
        runpy.run_path(prog_abs, run_name="__main__")
    except SystemExit as e:
        status = "systemexit" if (e.code in (None, 0)) else f"systemexit:{e.code}"
    except BaseException as e:  # noqa
        status = f"exception:{type(e).__name__}"
    finally:
        sys.settrace(None)
    try: sys.stdout.flush()
    except Exception: pass
    sys.stderr.write("\n@@COV " + json.dumps({"lines": sorted(hit), "exit": status}) + "\n")
    try: sys.stderr.flush()
    except Exception: pass

if __name__ == "__main__":
    main()
