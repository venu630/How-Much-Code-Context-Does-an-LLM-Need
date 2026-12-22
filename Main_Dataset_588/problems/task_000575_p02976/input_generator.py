import math
import string
import itertools
from hypothesis import strategies as st


def _safe(n, edges):
    m = len(edges)
    if m % 2 == 1:
        return True
    a = {}
    for t, u in edges:
        if t not in a:
            a[t] = []
        a[t].append(u)
        if u not in a:
            a[u] = []
        a[u].append(t)
    odds = 0
    oddkeys = []
    for k, v in a.items():
        if len(v) % 2 == 1:
            odds += 1
            if odds > 2:
                return True
            oddkeys.append(k)
    if oddkeys:
        start = oddkeys[0]
    else:
        start = list(a.keys())[0]
    try:
        while len(a) > 0:
            xxx = a[start].pop(0)
            if len(a[start]) == 0:
                del a[start]
            a[xxx].remove(start)
            if len(a[xxx]) == 0:
                del a[xxx]
            yyy = a[xxx].pop(0)
            if len(a[xxx]) == 0:
                del a[xxx]
            a[yyy].remove(xxx)
            if len(a[yyy]) == 0:
                del a[yyy]
            if yyy in a:
                start = yyy
            elif len(a) > 0:
                start = list(a.keys())[0]
            else:
                break
    except (KeyError, IndexError, ValueError):
        return False
    return True


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for t, u in edges:
        lines.append("%d %d" % (t, u))
    return "\n".join(lines) + "\n"


@st.composite
def _graph(draw):
    kind = draw(st.sampled_from(["tree", "random", "cycle", "dense", "path"]))
    if kind == "dense":
        n = draw(st.integers(2, 12))
    else:
        n = draw(st.integers(2, 100))
    edges = set()
    if kind == "cycle" and n >= 3:
        for i in range(1, n):
            edges.add((i, i + 1))
        edges.add((1, n))
    elif kind == "path":
        for i in range(1, n):
            edges.add((i, i + 1))
    else:
        for v in range(2, n + 1):
            p = draw(st.integers(1, v - 1))
            edges.add((p, v))
    maxm = n * (n - 1) // 2
    if kind in ("random", "dense", "cycle") and len(edges) < maxm:
        budget = min(maxm - len(edges), 200 - len(edges))
        if kind == "dense":
            k = draw(st.integers(0, budget))
        else:
            k = draw(st.integers(0, min(budget, 60)))
        pairs = draw(st.lists(st.tuples(st.integers(1, n), st.integers(1, n)),
                              min_size=k, max_size=k))
        for x, y in pairs:
            if x == y:
                continue
            e = (min(x, y), max(x, y))
            if len(edges) < 200:
                edges.add(e)
    edges = sorted(edges)
    perm = draw(st.permutations(list(range(1, n + 1))))
    order = draw(st.permutations(list(range(len(edges)))))
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    out = []
    for idx, i in enumerate(order):
        x, y = edges[i]
        x, y = perm[x - 1], perm[y - 1]
        if flips[idx]:
            x, y = y, x
        out.append((x, y))
    if not _safe(n, out):
        present = set((min(x, y), max(x, y)) for x, y in out)
        added = False
        if len(present) < maxm:
            for i in range(1, n + 1):
                for j in range(i + 1, n + 1):
                    if (i, j) not in present:
                        out.append((i, j))
                        added = True
                        break
                if added:
                    break
        else:
            out.pop()
    return _fmt(n, out)


def inputs():
    return _graph()


EXAMPLES = [
    "4 4\n1 2\n2 3\n3 4\n4 1\n",
    "5 5\n1 2\n2 3\n3 4\n2 5\n4 5\n",
    "2 1\n1 2\n",
    "3 2\n1 2\n2 3\n",
    "5 4\n1 2\n2 3\n3 4\n4 5\n",
    "5 4\n1 2\n1 3\n1 4\n1 5\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)] + [(200, 1)]),
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
]
