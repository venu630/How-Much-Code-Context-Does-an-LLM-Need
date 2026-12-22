# MASK_UNREACHABLE
from hypothesis import strategies as st
import itertools


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _complete(n):
    return list(itertools.combinations(range(1, n + 1), 2))


EXAMPLES = [
    "4 3\n1 3\n2 3\n3 4\n",
    "5 5\n1 3\n2 4\n3 4\n3 5\n4 5\n",
    "6 6\n1 2\n2 3\n3 4\n4 5\n5 6\n1 6\n",
    "2 1\n1 2\n",
    "3 1\n1 3\n",
    _fmt(15, _complete(15)),
    _fmt(15, [(i, i + 1) for i in range(1, 15)]),
    _fmt(15, [(1, 15)]),
    _fmt(10, _complete(10)),
    _fmt(15, [(1, k) for k in range(3, 16)] + [(2, k) for k in range(3, 16)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 15), st.integers(2, 6), st.just(15)))
    pairs = list(itertools.combinations(range(1, n + 1), 2))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = draw(st.integers(1, min(len(pairs), n + 2)))
        idx = draw(st.lists(st.integers(0, len(pairs) - 1), min_size=k, max_size=k, unique=True))
    elif mode == 1:
        removed = draw(st.lists(st.integers(0, len(pairs) - 1), max_size=min(len(pairs) - 1, 5), unique=True))
        rs = set(removed)
        idx = [i for i in range(len(pairs)) if i not in rs]
    else:
        mask = draw(st.lists(st.booleans(), min_size=len(pairs), max_size=len(pairs)))
        idx = [i for i, m in enumerate(mask) if m]
        if not idx:
            idx = [draw(st.integers(0, len(pairs) - 1))]
    idx = sorted(set(idx))
    edges = [pairs[i] for i in idx]
    edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _gen()
