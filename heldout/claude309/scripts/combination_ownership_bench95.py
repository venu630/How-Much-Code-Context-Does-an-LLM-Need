#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/combination_ownership_bench95.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-20 for empirical_bench_claude309_v1 (empirical validation of the Section 3 selections, four models, common-95 kit); mechanical path/name substitutions only, see PORT_LOG.json.
# PORTED 2026-11-01 for empirical_qwen_final91_grid3_v1 (Qwen, 91-task final_dataset kit, beta grid {0,0.4,0.6,0.8,1});
# mechanical path/name substitutions only, see PORT_LOG.json and the .port.diff next to this file.
"""
Multi-category combination construction for qwen_combination_error_calibration.

LINEAGE
  new     : qwen_combination_error_calibration/scripts/combination_ownership_v1.py
  imports : ablation_dataset/scripts/final56_ownership_v2.py   (frozen, unmodified)
  status  : NEW module. No frozen file is copied or edited. compute_ownership,
            apply_edits, normalise, subtract and intersect are imported and used
            verbatim; this module adds only the rule for combining several
            categories at once, which the single-category builder never needed.

WHAT THIS ADDS AND WHY

The released single-category builder applies exactly one category edit plan to
the baseline visible program. A combination needs the union of several plans
applied in ONE pass to the same baseline source, never sequentially to an
already-ablated file.

Owned spans are pairwise disjoint across categories -- that is the audited
property of the released dataset. EDIT plans are not. A Stage 0 probe over all
56 tasks and all 55 category pairs found 671 intersections, every one of them
the same shape and none of them a partial overlap:

    a line-deleting category (01-05) removes a physical line but RE-EMITS a
    preserved fragment of it -- the structural indentation, an inline body, a
    retained trailing comment, the line ending -- and an inner category
    (06, 07, 08, 09, 11) owns characters lying inside that fragment.

Classification of all 671, from audits/stage0_composition_feasibility_v1.json:
every colliding inner edit lies WHOLLY inside either the preserved part or the
destroyed part of the outer edit. Straddling edits: 0.

COMPOSITION RULE (Option A, approved before implementation)

  outer edit deletes [s,e) and writes back R
    inner edit inside the DESTROYED part   -> already removed; drop it
    inner edit inside the PRESERVED part   -> re-apply it INSIDE R, at the
                                              offset the preserved text occupies

So for S = {03, 07}:

    def even(n): return 1 if n%2==0 else 0
    --03--> return 1 if n%2==0 else 0          (03 preserves the inline body)
    --07--> 1 if n%2==0 else 0                 (07 then removes the return)

Every category in S is genuinely removed. The rejected alternative (outer wins,
inner dropped) would have left `return` visible at 395 sites despite 07 being
selected, systematically under-ablating the combination.

The rule is order independent: containment is a property of the frozen spans,
not of the order categories are processed, and outer categories never collide
with one another.

LOCATING PRESERVED TEXT INSIDE R

R is built by the frozen code as an ordered concatenation of preserved source
ranges, sometimes interleaved with synthesized text (a structural `pass`, a
two-space separator). Preserved ranges therefore appear in R verbatim and in
source order, so each is located by a single left-to-right scan with a moving
cursor. The scan is deterministic and is asserted, never assumed.

THE AUDIT INVARIANT

removed_source_spans(S) must equal exactly

    union over c in S of destroyed_spans(c)

computed independently from the frozen per-category plans. This is the formal
statement of "exactly the requested categories were removed, nothing more and
nothing less", and it is checked for every task and every subset. To make that
check exact, composition records per top-level edit which preserved source
ranges actually reach the output, so nothing is ever re-located inside an
already-cut replacement.

No model is called, no benchmark program is executed, no test is run.
"""
import sys
from pathlib import Path

ABLATION = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")

sys.dont_write_bytecode = True          # keep the frozen kit byte-clean
if str(ABLATION / "scripts") not in sys.path:
    sys.path.insert(0, str(ABLATION / "scripts"))

from bench_claude309_ownership_v2 import (      # noqa: E402  frozen, imported not copied
    CATEGORIES, CATEGORY_NAME, VARIANT_NAME, MASK,
    compute_ownership, apply_edits, normalise, subtract, intersect,
)

CATEGORY_NUMBERS = [n for n, _, _ in CATEGORIES]


class CompositionError(ValueError):
    pass


def preserved_spans(own, category):
    """Source ranges an edit plan re-emits verbatim: edit ranges minus destroyed."""
    ranges = normalise([(s, e) for s, e, _ in own[category]["edits"] if e > s])
    return subtract(ranges, normalise(own[category]["destroyed_spans"]))


def _locate(visible, replacement, runs, where):
    """Offsets at which each preserved run appears inside the replacement text."""
    offsets, cursor = {}, 0
    for start, end in runs:
        text = visible[start:end]
        if not text:
            offsets[(start, end)] = cursor
            continue
        idx = replacement.find(text, cursor)
        if idx < 0:
            raise CompositionError(
                "%s: preserved source range %s is not present verbatim in the "
                "replacement text; the composition rule cannot be applied safely"
                % (where, (start, end)))
        offsets[(start, end)] = idx
        cursor = idx + len(text)
    return offsets


def build_combination_edits(visible, own, subset):
    """Top-level edit plan for `subset`, applied in a single pass to `visible`.

    Returns (composed, stats) where composed is a list of
    (start, end, replacement, surviving_source_spans).
    """
    subset = sorted(set(subset))
    if not subset:
        raise CompositionError("subset must be non-empty")
    for c in subset:
        if c not in CATEGORY_NUMBERS:
            raise CompositionError("unknown category %r" % (c,))

    plans = {c: [(s, e, r) for s, e, r in own[c]["edits"] if e > s] for c in subset}
    pres = {c: preserved_spans(own, c) for c in subset}

    flat = [(s, e, r, c) for c in subset for (s, e, r) in plans[c]]

    def contained_by(x):
        xs, xe, _, xc = x
        for ys, ye, _, yc in flat:
            if yc == xc:
                continue
            if ys <= xs and xe <= ye and (ye - ys) > (xe - xs):
                return (ys, ye, yc)
        return None

    top, nested = [], []
    for x in flat:
        owner = contained_by(x)
        (nested if owner else top).append((x, owner))

    stats = dict(top_level_edits=len(top), nested_edits=len(nested),
                 nested_into_preserved=0, nested_into_destroyed=0)

    composed = []
    for (xs, xe, xr, xc), _ in top:
        # Preserved runs are merged across adjacent edits by normalise, so a run
        # can straddle an edit boundary. CLIP to this edit rather than filtering by
        # containment, which would silently drop a straddling run and make both the
        # nesting classification and the survival accounting wrong.
        runs = intersect(pres[xc], [(xs, xe)])
        inner = [n for n, owner in nested
                 if owner[0] == xs and owner[1] == xe and owner[2] == xc]
        if not inner:
            composed.append((xs, xe, xr, runs))
            continue

        offsets = _locate(visible, xr, runs, "category %02d edit %s" % (xc, (xs, xe)))
        destroyed = normalise(own[xc]["destroyed_spans"])

        cuts, cut_source = [], []
        for (ys, ye, _yr, yc) in inner:
            in_pres = intersect([(ys, ye)], runs)
            in_dest = intersect([(ys, ye)], destroyed)
            if in_pres and in_dest:
                raise CompositionError(
                    "category %02d edit %s straddles the preserved/destroyed boundary "
                    "of category %02d edit %s" % (yc, (ys, ye), xc, (xs, xe)))
            if in_dest:
                stats["nested_into_destroyed"] += 1
                continue
            if not in_pres:
                raise CompositionError(
                    "category %02d edit %s lies in neither the preserved nor the "
                    "destroyed part of category %02d edit %s" % (yc, (ys, ye), xc, (xs, xe)))
            stats["nested_into_preserved"] += 1
            run = next((a, b) for a, b in runs if a <= ys and ye <= b)
            base = offsets[run]
            cuts.append((base + (ys - run[0]), base + (ye - run[0])))
            cut_source.append((ys, ye))

        out = xr
        for a, b in sorted(normalise(cuts), reverse=True):
            if not (0 <= a <= b <= len(out)):
                raise CompositionError(
                    "computed cut %s falls outside the replacement of category %02d"
                    % ((a, b), xc))
            out = out[:a] + out[b:]
        composed.append((xs, xe, out, subtract(runs, cut_source)))

    composed.sort()
    for left, right in zip(composed, composed[1:]):
        if left[1] > right[0]:
            raise CompositionError(
                "top-level edits overlap: %s / %s" % (left[:2], right[:2]))
    return composed, stats


def surviving_and_removed(visible, composed):
    """Source ranges that survive into the output, and those that were removed."""
    n = len(visible)
    covered = normalise([(s, e) for s, e, _r, _k in composed])
    survives = subtract([(0, n)], covered)
    for _s, _e, _r, keep in composed:
        survives.extend(keep)
    survives = normalise(survives)
    return survives, subtract([(0, n)], survives)


def transform_combination(visible, own, subset):
    """Build the combination-ablated visible source. Order independent."""
    composed, stats = build_combination_edits(visible, own, subset)
    out = apply_edits(visible, [(s, e, r) for s, e, r, _k in composed])
    if out.count(MASK) != 1:
        raise CompositionError(
            "subset %s changed the [MASK] count to %d" % (sorted(subset), out.count(MASK)))
    return out, composed, stats


def audit_removed_spans(visible, own, subset, composed):
    """The invariant: removed source == union of destroyed spans of the chosen categories."""
    _survives, removed = surviving_and_removed(visible, composed)
    expected = normalise([sp for c in subset for sp in own[c]["destroyed_spans"]])
    return removed == expected, removed, expected
