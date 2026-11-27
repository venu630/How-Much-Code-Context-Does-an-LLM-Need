import math
import string
import itertools
from hypothesis import strategies as st

T_MAX = 10000


def _resolve_extra(V, existing, count, pairs):
    """Add `count` new edges, using the hinted pairs, falling back to a deterministic scan."""
    out = []
    idx = 0
    while len(out) < count:
        if idx < len(pairs):
            u, v = pairs[idx]
        else:
            u, v = (idx % V) + 1, ((idx * 7 + 3) % V) + 1
        idx += 1
        found = False
        for du in range(V):
            uu = ((u - 1 + du) % V) + 1
            for dv in range(V):
                vv = ((v - 1 + dv) % V) + 1
                if uu == vv:
                    continue
                key = (min(uu, vv), max(uu, vv))
                if key in existing:
                    continue
                existing.add(key)
                out.append(key)
                found = True
                break
            if found:
                break
    return out


def _format(V, edges, weights, f, steps):
    lines = ["%d %d" % (V, len(edges))]
    for (u, v), d in zip(edges, weights):
        lines.append("%d %d %d" % (u, v, d))
    lines.append(" ".join(str(x) for x in f))
    lines.append(str(T_MAX))
    oid = 0
    for dst in steps:
        if dst is None:
            lines.append("0")
            lines.append("0")
        else:
            oid += 1
            lines.append("1")
            lines.append("%d %d" % (oid, dst))
            lines.append("1")
            lines.append(str(oid))
        lines.append("OK")
        lines.append("0")
    return "\n".join(lines) + "\n"


def _build(V, E, parent_fn, wfn, ffn, steps):
    existing = set()
    edges = []
    for i in range(2, V + 1):
        p = parent_fn(i)
        key = (min(i, p), max(i, p))
        existing.add(key)
        edges.append(key)
    hints = [((k * 13) % V + 1, (k * 29 + 5) % V + 1) for k in range(E - (V - 1))]
    edges += _resolve_extra(V, existing, E - (V - 1), hints)
    weights = [wfn(k) for k in range(len(edges))]
    f = [0] + [ffn(i) for i in range(2, V + 1)]
    return _format(V, edges, weights, f, steps)


def _maxd(V):
    return math.ceil(4 * math.sqrt(2 * V))


EXAMPLES = [
    _build(200, 300, lambda i: i - 1, lambda k: 1, lambda i: 1, []),
    _build(200, 400, lambda i: i // 2, lambda k: _maxd(200), lambda i: 2, [None, 5, None]),
    _build(400, 600, lambda i: 1, lambda k: (k % _maxd(400)) + 1,
           lambda i: 1 + (i % 2), [3, 4, None, 200]),
    _build(400, 800, lambda i: (i * 7) % (i - 1) + 1, lambda k: (k * 3) % 5 + 1,
           lambda i: 1 if i % 3 else 2, [None]),
    _build(301, 452, lambda i: max(1, i - 3), lambda k: 2, lambda i: 2 if 100 < i < 150 else 1,
           [2, 3, 4, 5, 6]),
    _build(257, 500, lambda i: (i - 1) // 3 + 1, lambda k: (k % 2) + 1, lambda i: 1, []),
    _build(350, 700, lambda i: i - 1, lambda k: _maxd(350) if k % 2 else 1, lambda i: 1,
           [None, None, 17]),
]


@st.composite
def _gen(draw):
    V = draw(st.one_of(st.sampled_from([200, 201, 400]), st.integers(200, 400)))
    Emin = (3 * V + 1) // 2
    Emax = 2 * V
    E = draw(st.one_of(st.sampled_from([Emin, Emax]), st.integers(Emin, Emax)))
    maxd = _maxd(V)
    wmax = draw(st.one_of(st.sampled_from([1, 2, maxd]), st.integers(1, maxd)))
    tree_kind = draw(st.sampled_from(["path", "star", "random", "binary"]))
    existing = set()
    edges = []
    for i in range(2, V + 1):
        if tree_kind == "path":
            p = i - 1
        elif tree_kind == "star":
            p = 1
        elif tree_kind == "binary":
            p = i // 2
        else:
            p = draw(st.integers(1, i - 1))
        key = (min(i, p), max(i, p))
        existing.add(key)
        edges.append(key)
    # optional relabeling of vertices 2..V
    if draw(st.booleans()):
        perm = draw(st.permutations(list(range(2, V + 1))))
        mp = {1: 1}
        for a, b in zip(range(2, V + 1), perm):
            mp[a] = b
        edges = [(min(mp[u], mp[v]), max(mp[u], mp[v])) for u, v in edges]
        existing = set(edges)
    extra = E - (V - 1)
    pairs = draw(st.lists(st.tuples(st.integers(1, V), st.integers(1, V)),
                          min_size=extra, max_size=extra))
    edges += _resolve_extra(V, existing, extra, pairs)
    weights = draw(st.lists(st.integers(1, wmax), min_size=E, max_size=E))
    fv = draw(st.lists(st.sampled_from([1, 2]), min_size=V - 1, max_size=V - 1))
    f = [0] + fv
    steps = draw(st.lists(st.one_of(st.none(), st.integers(2, V)), min_size=0, max_size=6))
    return _format(V, edges, weights, f, steps)


def inputs():
    return _gen()
