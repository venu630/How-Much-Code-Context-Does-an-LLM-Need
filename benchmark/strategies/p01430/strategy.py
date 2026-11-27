import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges, queries):
    lines = ["%d %d %d" % (n, len(edges), len(queries))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    for m, a, b in queries:
        lines.append("%d %d %d" % (m, a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 1 2\n1 2\n2 1 2\n1 2 1\n",
    "3 0 4\n1 2 3\n1 2 1\n1 3 1\n2 2 3\n",
    "6 4 8\n1 2\n1 3\n4 6\n5 6\n1 2 4\n1 3 5\n1 2 5\n1 3 4\n2 2 4\n2 3 5\n1 2 4\n2 2 1\n",
    "12 38 6\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n2 6\n2 7\n2 8\n2 12\n3 4\n3 5\n3 6\n3 7\n3 8\n4 5\n4 6\n4 7\n4 8\n5 6\n5 7\n5 8\n6 7\n6 8\n6 9\n6 10\n6 12\n7 8\n7 9\n7 10\n8 9\n8 10\n9 10\n9 11\n9 12\n10 11\n11 12\n2 6 12\n2 9 12\n1 9 12\n1 6 12\n2 6 12\n1 6 12\n",
    "5 10 6\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n2 1 5\n2 2 5\n2 3 4\n2 1 2\n1 1 5\n2 4 5\n",
    "200 199 5\n" + "".join("%d %d\n" % (i, i + 1) for i in range(1, 200))
    + "2 100 101\n1 100 101\n1 1 200\n2 1 200\n2 1 2\n",
    "4 0 3\n1 1 4\n2 4 1\n1 2 3\n",
    "4 3 4\n1 2\n2 3\n3 4\n2 3 2\n1 2 3\n2 1 2\n2 4 3\n",
]


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 9))
    if big == 0:
        n = draw(st.integers(2, 150))
    else:
        n = draw(st.integers(2, 15))
    maxe = n * (n - 1) // 2
    if n <= 25:
        allp = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
        mask = draw(st.lists(st.booleans(), min_size=len(allp), max_size=len(allp)))
        dens = draw(st.integers(0, 4))
        edges = []
        for p, m in zip(allp, mask):
            if m or dens == 4:
                edges.append(p)
        if dens == 0:
            edges = edges[: len(edges) // 3]
        if len(edges) > 400:
            edges = edges[:400]
    else:
        k = draw(st.integers(0, min(400, maxe)))
        raw = draw(st.lists(st.tuples(st.integers(1, n), st.integers(1, n - 1)),
                            min_size=k, max_size=k))
        s = set()
        edges = []
        for a, b in raw:
            if b >= a:
                b += 1
            p = (min(a, b), max(a, b))
            if p not in s:
                s.add(p)
                edges.append(p)
    # randomize orientation of edges in output
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    out_edges = [(b, a) if f else (a, b) for (a, b), f in zip(edges, flips)]

    cur = set(edges)
    q = draw(st.integers(1, 150))
    queries = []
    for _ in range(q):
        if len(cur) == 0:
            do_del = False
        elif len(cur) == maxe:
            do_del = True
        else:
            do_del = draw(st.integers(0, 9)) < 6
        flip = draw(st.booleans())
        if do_del:
            lst = sorted(cur)
            # bias toward edges touching 1 or n
            pref = [p for p in lst if p[0] == 1 or p[1] == n]
            if pref and draw(st.booleans()):
                p = pref[draw(st.integers(0, len(pref) - 1))]
            else:
                p = lst[draw(st.integers(0, len(lst) - 1))]
            cur.discard(p)
            a, b = p
            queries.append((2, b, a) if flip else (2, a, b))
        else:
            p = None
            for _t in range(20):
                a = draw(st.integers(1, n))
                b = draw(st.integers(1, n - 1))
                if b >= a:
                    b += 1
                c = (min(a, b), max(a, b))
                if c not in cur:
                    p = c
                    break
            if p is None:
                for a in range(1, n + 1):
                    for b in range(a + 1, n + 1):
                        if (a, b) not in cur:
                            p = (a, b)
                            break
                    if p:
                        break
            cur.add(p)
            a, b = p
            queries.append((1, b, a) if flip else (1, a, b))
    return _fmt(n, out_edges, queries)


def inputs():
    return _gen()
