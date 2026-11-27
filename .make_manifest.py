#!/usr/bin/env python3
"""Writes MANIFEST.csv (path,bytes,sha256,group) and CHECKSUMS.sha256 for every file of the package (run from the package root)."""
import csv, hashlib, os, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
rows = []
for dp, dn, fn in os.walk(root):
    dn[:] = sorted(d for d in dn if d != ".git")
    for n in sorted(fn):
        p = os.path.join(dp, n); rel = os.path.relpath(p, root)
        if rel in ("MANIFEST.csv", "CHECKSUMS.sha256") or n.startswith(".make_manifest"): continue
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
        rows.append((rel, os.path.getsize(p), h.hexdigest(), rel.split("/")[0]))
with open(os.path.join(root, "MANIFEST.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["path", "bytes", "sha256", "group"]); w.writerows(rows)
with open(os.path.join(root, "CHECKSUMS.sha256"), "w") as f:
    for rel, _, h, _ in rows: f.write(f"{h}  {rel}\n")
print(len(rows), "files", sum(r[1] for r in rows) / 1e9, "GB")
