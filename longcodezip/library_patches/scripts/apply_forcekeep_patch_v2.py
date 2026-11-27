#!/usr/bin/env python3
"""Add an optional `force_keep_pattern` to LongCodeZip.compress_code_file (v2, cross-chunk).

Protected lines = the line containing the pattern + its enclosing block headers in the WHOLE
program (lines with smaller indentation ending in ':', walked upwards: for/while/if/def/class).
Coarse stage: every function chunk containing a protected line is passed as force_context_ids.
Fine stage: any entropy block containing a protected line is added to preserved_block_indices.
Default None => library behaviour unchanged. Idempotent."""
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
if "force_keep_pattern" in s:
    print("already patched"); sys.exit(0)
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)
rep("        use_knapsack: bool = True,\n        repeat_instruction_at_end: bool = True,\n    ):",
    "        use_knapsack: bool = True,\n        repeat_instruction_at_end: bool = True,\n        force_keep_pattern: str = None,\n    ):")
rep("""        selected_contexts, selected_indices, dynamic_ratios, demonstrations_sort = self.control_context_budget(
            code_chunks,
            target_token=target_token,
            question=query,
            reorder_context="original",  # Keep original order to maintain code structure
            condition_in_question="prefix",
            context_budget=context_budget,
            dynamic_context_compression_ratio=dynamic_compression_ratio,
        )""",
"""        force_ids = None
        _fk_prot = set()
        if force_keep_pattern and force_keep_pattern in code:
            _olines = code.split('\\n')
            _m = next(li for li, l in enumerate(_olines) if force_keep_pattern in l)
            _fk_prot = {_olines[_m]}
            _ind = len(_olines[_m]) - len(_olines[_m].lstrip())
            for li in range(_m - 1, -1, -1):
                l = _olines[li]
                if not l.strip():
                    continue
                i2 = len(l) - len(l.lstrip())
                if i2 < _ind and l.rstrip().endswith(':'):
                    _fk_prot.add(l); _ind = i2
                if i2 == 0:
                    break
            force_ids = [ci for ci, ch in enumerate(code_chunks) if any(cl in _fk_prot for cl in ch.split('\\n'))]
            logger.debug(f"force_keep_pattern: protected lines {sorted(_fk_prot)}; forced chunks {force_ids}")
        selected_contexts, selected_indices, dynamic_ratios, demonstrations_sort = self.control_context_budget(
            code_chunks,
            target_token=target_token,
            question=query,
            reorder_context="original",  # Keep original order to maintain code structure
            condition_in_question="prefix",
            force_context_ids=list(force_ids) if force_ids else None,
            context_budget=context_budget,
            dynamic_context_compression_ratio=dynamic_compression_ratio,
        )""")
rep("""                                    break  # Only check first non-empty line of each block

""",
"""                                    break  # Only check first non-empty line of each block

                        # Force-keep: protect blocks holding the pattern line or an enclosing header
                        if _fk_prot:
                            for block_idx, block in enumerate(chunk_lines):
                                if any(bl in _fk_prot for bl in block.split('\\n')):
                                    preserved_block_indices.add(block_idx)

""")
p.write_text(s); print("patched", p)
