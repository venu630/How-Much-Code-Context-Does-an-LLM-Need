#!/usr/bin/env python3
"""
Run a Python program on stdin and report whether any line in [start_line, end_line] of that file executed.
Usage: python run_traced.py <program.py> <start_line> <end_line>   (stdin = program input)
Prints the program's stdout to stdout; the last stderr line is '@@TRACE {json}':
  {"mask_hit": bool, "mask_lines_hit": [..], "exit": "ok|exception|systemexit"}
Tracing is restricted to code objects whose filename is the program file.
"""
import io, json, os, runpy, sys

def main():
    prog, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    prog_abs = os.path.abspath(prog)
    hit = set()
    want = range(start, end + 1)

    def local_tracer(frame, event, arg):
        if event == "line":
            ln = frame.f_lineno
            if start <= ln <= end:
                hit.add(ln)
        return local_tracer

    def global_tracer(frame, event, arg):
        if event == "call" and frame.f_code.co_filename == prog_abs:
            return local_tracer
        return None

    status = "ok"
    sys.argv = [prog]
    sys.settrace(global_tracer)
    try:
        runpy.run_path(prog_abs, run_name="__main__")
    except SystemExit as e:
        status = "systemexit" if (e.code in (None, 0)) else f"systemexit:{e.code}"
    except BaseException as e:  # noqa
        status = f"exception:{type(e).__name__}"
    finally:
        sys.settrace(None)
    try:
        sys.stdout.flush()
    except Exception:
        pass
    rec = json.dumps({"mask_hit": bool(hit), "mask_lines_hit": sorted(hit), "exit": status})
    sys.stderr.write("\n@@TRACE " + rec + "\n")
    try:
        sys.stderr.flush()
    except Exception:
        pass

if __name__ == "__main__":
    main()
