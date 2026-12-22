import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(V, edges, tmax, orders):
    # orders: dict t -> dst ; ids assigned sequentially in time order
    lines = ["%d %d" % (V, len(edges))]
    for (u, w, d) in edges:
        lines.append("%d %d %d" % (u, w, d))
    lines.append(str(tmax))
    oid = 0
    for t in range(tmax):
        if t in orders:
            oid += 1
            lines.append("1")
            lines.append("%d %d" % (oid, orders[t]))
        else:
            lines.append("0")
    return "\n".join(lines) + "\n"


SAMPLE = """5 7
1 2 5
5 3 4
2 4 8
1 5 1
2 3 3
4 5 3
4 3 9
4
1
1 2
1
2 5
1
3 4
0
"""

EXAMPLES = [
    SAMPLE,
    _fmt(2, [(1, 2, 1)], 1, {0: 2}),
    _fmt(2, [(1, 2, 3)], 10, {0: 2, 4: 2, 5: 2}),
    _fmt(4, [(1, 2, 2), (2, 3, 2), (3, 4, 2)], 30, {0: 2, 3: 4}),
    _fmt(4, [(1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 1, 3)], 30, {0: 3, 1: 2, 7: 4}),
    _fmt(5, [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (1, 5, 1), (2, 4, 2)], 6, {}),
    _fmt(10,
         [(i, i + 1, (i % 4) + 1) for i in range(1, 10)] + [(10, 1, 2), (1, 5, 3), (3, 8, 2), (2, 7, 4)],
         400,
         {t: (t % 9) + 2 for t in range(380)}),
    _fmt(200,
         [(i, i + 1, (i % 7) + 1) for i in range(1, 200)] + [(i, i + 10, (i % 5) + 2) for i in range(1, 191)],
         60,
         {t: (t * 37) % 199 + 2 for t in range(0, 57, 3)}),
]


@st.composite
def _gen(draw):
    V = draw(st.one_of(st.integers(2, 6), st.integers(2, 25), st.integers(30, 60)))
    perm = draw(st.permutations(list(range(1, V + 1))))
    maxw = draw(st.sampled_from([1, 3, 10, 30]))
    edges = set()
    elist = []
    for i in range(1, V):
        p = draw(st.integers(0, i - 1))
        a, b = perm[i], perm[p]
        key = (min(a, b), max(a, b))
        edges.add(key)
        elist.append(key)
    nonedges = [(a, b) for a in range(1, V + 1) for b in range(a + 1, V + 1) if (a, b) not in edges]
    if nonedges:
        extra = draw(st.lists(st.sampled_from(nonedges), unique=True, max_size=min(len(nonedges), V + 5)))
        elist.extend(extra)
    elist = draw(st.permutations(elist))
    full = []
    for (a, b) in elist:
        d = draw(st.integers(1, maxw))
        if draw(st.booleans()):
            a, b = b, a
        full.append((a, b, d))
    if V <= 25:
        tmax = draw(st.integers(1, 200))
    else:
        tmax = draw(st.integers(1, 80))
    prob = draw(st.sampled_from([0.1, 0.3, 0.6, 1.0]))
    flags = draw(st.lists(st.integers(0, 9), min_size=tmax, max_size=tmax))
    dsts = draw(st.lists(st.integers(2, V), min_size=tmax, max_size=tmax))
    force_first = draw(st.booleans())
    orders = {}
    for t in range(tmax):
        if flags[t] < prob * 10 or (t == 0 and force_first):
            orders[t] = dsts[t]
    return _fmt(V, full, tmax, orders)


def inputs():
    return _gen()
