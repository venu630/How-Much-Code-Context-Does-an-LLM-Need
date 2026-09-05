#!/usr/bin/env python3
"""
Sandboxed execution of untrusted corpus programs.

Every safeguard here is empirically validated by 08_validate_sandbox.py. Nothing
is claimed unless a hostile probe program demonstrates it firing.

Design notes
------------
stdout/stderr are redirected to FILES inside the isolated working directory, not
pipes, so RLIMIT_FSIZE actually bounds them (a pipe would not be limited) and a
runaway program cannot exhaust our memory. We then read back at most
max_stdout_bytes.

RLIMIT_NPROC is enforced by the kernel against the TASK (thread) count of the
whole real UID, not against this program alone. The ambient task count for this
account is ~638 (VSCode server threads dominate), so a naive limit of 256 sat
BELOW ambient and silently blocked every fork - making subprocess creation
impossible and preventing the process-group-kill safeguard from being
demonstrated at all. The limit is therefore set to 2048, comfortably above
ambient, leaving an effective budget of roughly 1400 tasks for the program under
test while still stopping a fork bomb.

Hash randomisation is deliberately LEFT ENABLED (PYTHONHASHSEED is not set). A
program whose output depends on set/dict iteration order will then produce
different stdout across repeated runs and be caught by the Stage 9 stability
check, which is exactly what we want. Pinning the seed would hide that fragility
instead of rejecting it.
"""
from __future__ import annotations

import os
import resource
import json
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

# temp execution roots live on /ourdisk (8.5 TB free), never on / (90% full)
# and never inside the raw corpus directory.
SANDBOX_ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset/tmp_exec")
RAW_CORPUS_ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/PaperA_CodeNet_Completion")

DEFAULTS = dict(
    timeout_seconds=10,
    memory_bytes=2 * 1024 ** 3,     # RLIMIT_AS
    cpu_seconds=15,                 # RLIMIT_CPU (> wall timeout, wall kill is primary)
    max_processes=2048,             # RLIMIT_NPROC (see note below)
    max_file_bytes=64 * 1024 ** 2,  # RLIMIT_FSIZE
    max_stdout_bytes=1024 * 1024,
    max_stderr_bytes=256 * 1024,
    network_isolation=True,
)


def _preexec(memory_bytes, cpu_seconds, max_processes, max_file_bytes):
    def fn():
        os.setsid()  # own process group, so we can kill the WHOLE tree
        resource.setrlimit(resource.RLIMIT_AS, (memory_bytes, memory_bytes))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds))
        resource.setrlimit(resource.RLIMIT_NPROC, (max_processes, max_processes))
        resource.setrlimit(resource.RLIMIT_FSIZE, (max_file_bytes, max_file_bytes))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    return fn


def _sanitized_env(workdir: Path) -> dict:
    return {
        "PATH": "/usr/bin:/bin",
        "HOME": str(workdir),
        "TMPDIR": str(workdir),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "PYTHONIOENCODING": "utf-8",
        "PYTHONDONTWRITEBYTECODE": "1",
        # PYTHONHASHSEED intentionally NOT set - see module docstring.
    }


TRACER = r"""
import sys, runpy, json, os
target = os.environ["TRACE_TARGET"]
outp = os.environ["TRACE_OUT"]
mon = sys.monitoring
TOOL = 2
lines = set()
err = None

def cb(code, line_number):
    # Coverage only needs FIRST execution of each line, so returning DISABLE
    # switches the event off for that exact location. Overhead is therefore
    # near zero even for hot loops - unlike sys.settrace, which fires forever.
    if code.co_filename == target:
        lines.add(line_number)
    return mon.DISABLE

mon.use_tool_id(TOOL, "cov")
mon.register_callback(TOOL, mon.events.LINE, cb)
mon.set_events(TOOL, mon.events.LINE)
try:
    runpy.run_path(target, run_name="__main__")
except SystemExit as e:
    if e.code not in (0, None):
        err = "SystemExit:%r" % (e.code,)
except BaseException as e:
    err = type(e).__name__ + ": " + str(e)[:200]
finally:
    try:
        mon.set_events(TOOL, 0)
        mon.free_tool_id(TOOL)
    except Exception:
        pass
    with open(outp, "w") as f:
        json.dump({"lines": sorted(lines), "error": err}, f)
"""


def run_traced(source_text: str, stdin_data: str = "", **kw) -> dict:
    """Execute under line monitoring and return the set of executed line numbers.

    Same safeguards as run_program. The tracer harness always exits 0 so the
    coverage file can be read back; whether the program itself failed is carried
    in the 'program_error' field.
    """
    cfg = {**DEFAULTS, **kw}
    SANDBOX_ROOT.mkdir(parents=True, exist_ok=True)
    workdir = Path(tempfile.mkdtemp(prefix="trace_", dir=str(SANDBOX_ROOT)))
    assert RAW_CORPUS_ROOT not in workdir.parents

    prog = workdir / "program.py"
    prog.write_text(source_text, encoding="utf-8")
    harness = workdir / "_tracer.py"
    harness.write_text(TRACER, encoding="utf-8")
    covp = workdir / "coverage.json"
    out_p = workdir / "stdout.bin"
    err_p = workdir / "stderr.bin"
    in_p = workdir / "stdin.bin"
    in_p.write_bytes(stdin_data.encode("utf-8"))

    env = _sanitized_env(workdir)
    env["TRACE_TARGET"] = str(prog)
    env["TRACE_OUT"] = str(covp)

    argv = [sys.executable, "-I", "-S", str(harness)]
    if cfg["network_isolation"]:
        argv = ["unshare", "--user", "--net"] + argv

    timed_out = False
    rc = None
    proc = None
    started = time.time()
    try:
        with in_p.open("rb") as fin, out_p.open("wb") as fout, err_p.open("wb") as ferr:
            proc = subprocess.Popen(argv, stdin=fin, stdout=fout, stderr=ferr,
                                    cwd=str(workdir), env=env,
                                    preexec_fn=_preexec(cfg["memory_bytes"],
                                                        cfg["cpu_seconds"],
                                                        cfg["max_processes"],
                                                        cfg["max_file_bytes"]),
                                    close_fds=True)
            try:
                rc = proc.wait(timeout=cfg["timeout_seconds"])
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                except ProcessLookupError:
                    pass
                try:
                    rc = proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    rc = None
    finally:
        if proc is not None and proc.poll() is None:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except Exception:  # noqa: BLE001
                pass

    lines, perr, trace_ok = [], None, False
    if covp.exists():
        try:
            d = json.loads(covp.read_text())
            lines = d.get("lines", [])
            perr = d.get("error")
            trace_ok = True
        except Exception:  # noqa: BLE001
            pass
    with out_p.open("rb") as f:
        stdout = f.read(cfg["max_stdout_bytes"])

    shutil.rmtree(workdir, ignore_errors=True)
    return {"executed_lines": lines, "program_error": perr,
            "trace_ok": trace_ok and not timed_out,
            "timed_out": timed_out, "harness_exit": rc,
            "stdout_raw": stdout,
            "duration_seconds": round(time.time() - started, 3)}


def sweep_stale_workdirs(older_than_seconds: int = 300) -> int:
    """Remove abandoned run_* dirs. A killed process can occasionally leave one
    behind, and long execution stages must not accumulate them."""
    removed = 0
    if not SANDBOX_ROOT.exists():
        return 0
    now = time.time()
    for d in SANDBOX_ROOT.glob("run_*"):
        try:
            if d.is_dir() and now - d.stat().st_mtime > older_than_seconds:
                shutil.rmtree(d, ignore_errors=True)
                removed += 1
        except Exception:  # noqa: BLE001
            pass
    return removed


def network_isolation_available() -> bool:
    try:
        r = subprocess.run(["unshare", "--user", "--net", "true"],
                           capture_output=True, timeout=15)
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False


def run_program(source_text: str, stdin_data: str = "", **kw) -> dict:
    """Execute source_text as a Python program under all safeguards."""
    cfg = {**DEFAULTS, **kw}
    SANDBOX_ROOT.mkdir(parents=True, exist_ok=True)
    workdir = Path(tempfile.mkdtemp(prefix="run_", dir=str(SANDBOX_ROOT)))

    # hard guarantee: never execute inside the raw corpus tree
    assert RAW_CORPUS_ROOT not in workdir.parents and workdir != RAW_CORPUS_ROOT

    prog = workdir / "program.py"
    prog.write_text(source_text, encoding="utf-8")
    out_p = workdir / "stdout.bin"
    err_p = workdir / "stderr.bin"
    in_p = workdir / "stdin.bin"
    in_p.write_bytes(stdin_data.encode("utf-8"))

    argv = [sys.executable, "-I", "-S", str(prog)]
    if cfg["network_isolation"]:
        argv = ["unshare", "--user", "--net"] + argv

    started = time.time()
    timed_out = False
    rc = None
    proc = None
    try:
        with in_p.open("rb") as fin, out_p.open("wb") as fout, err_p.open("wb") as ferr:
            proc = subprocess.Popen(
                argv,                       # list form; shell=True is never used
                stdin=fin, stdout=fout, stderr=ferr,
                cwd=str(workdir),
                env=_sanitized_env(workdir),
                preexec_fn=_preexec(cfg["memory_bytes"], cfg["cpu_seconds"],
                                    cfg["max_processes"], cfg["max_file_bytes"]),
                close_fds=True,
            )
            try:
                rc = proc.wait(timeout=cfg["timeout_seconds"])
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                except ProcessLookupError:
                    pass
                try:
                    rc = proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    rc = None
    finally:
        if proc is not None and proc.poll() is None:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except Exception:  # noqa: BLE001
                pass

    duration = time.time() - started
    stdout_full = out_p.stat().st_size if out_p.exists() else 0
    stderr_full = err_p.stat().st_size if err_p.exists() else 0
    with out_p.open("rb") as f:
        stdout = f.read(cfg["max_stdout_bytes"])
    with err_p.open("rb") as f:
        stderr = f.read(cfg["max_stderr_bytes"])

    shutil.rmtree(workdir, ignore_errors=True)

    return {
        "exit_code": rc,
        "timed_out": timed_out,
        "duration_seconds": round(duration, 4),
        "stdout": stdout.decode("utf-8", errors="replace"),
        "stderr": stderr.decode("utf-8", errors="replace"),
        "stdout_bytes": stdout_full,
        "stderr_bytes": stderr_full,
        "stdout_truncated": stdout_full > cfg["max_stdout_bytes"],
        "stderr_truncated": stderr_full > cfg["max_stderr_bytes"],
        "stdout_raw": stdout,      # exact bytes, for byte-identical comparison
        "crashed": (rc is not None and rc != 0) or timed_out,
    }
