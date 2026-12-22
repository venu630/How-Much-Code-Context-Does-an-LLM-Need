import math
import string
import itertools
from hypothesis import strategies as st


def _dijkstra(n, adj, src):
    INF = float('inf')
    dist = [INF] * (n + 1)
    used = [False] * (n + 1)
    dist[src] = 0
    for _ in range(n):
        u = -1
        best = INF
        for v in range(1, n + 1):
            if not used[v] and dist[v] < best:
                best = dist[v]
                u = v
        if u == -1:
            break
        used[u] = True
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist


def _build_input(n, s, t, edges):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    ds = _dijkstra(n, adj, s)
    dt = _dijkstra(n, adj, t)
    lines = ["%d %d %d" % (n, s, t)]
    dst = ds[t]
    lines.append(str(dst))
    m = []
    for i in range(1, n + 1):
        if i == s or i == t:
            continue
        a = ds[i]
        b = dt[i]
        lines.append(str(a))
        lines.append(str(b))
        if a + b == dst:
            m.append((i, a))
    if m:
        m.sort(key=lambda x: x[1])
        b0 = m[0][0]
        db = _dijkstra(n, adj, b0)
        for nex, _ in m[1:]:
            lines.append(str(db[nex]))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 1 2\n1\n",
    "2 2 1\n1\n",
    "3 1 3\n2\n1\n1\n",
    "3 1 3\n1\n1\n1\n",
    "4 1 4\n3\n1\n2\n2\n1\n1\n",
    "4 4 1\n3\n2\n1\n1\n2\n1\n",
    "5 2 3\n2\n1\n1\n2\n2\n2\n2\n",
    "6 1 4\n3\n1\n2\n2\n1\n2\n1\n1\n2\n2\n1\n3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=6),
        st.integers(min_value=3, max_value=30),
        st.integers(min_value=3, max_value=100),
    ))
    s = draw(st.integers(min_value=1, max_value=n))
    t = draw(st.integers(min_value=1, max_value=n).filter(lambda x: x != s))
    perm = draw(st.permutations(list(range(1, n + 1))))
    weighted = draw(st.integers(min_value=0, max_value=3)) == 0
    wst = st.integers(min_value=1, max_value=5) if weighted else st.just(1)
    shape = draw(st.sampled_from(["random", "path", "star"]))
    edges = []
    seen = set()
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        else:
            p = draw(st.integers(min_value=0, max_value=i - 1))
        u, v = perm[p], perm[i]
        w = draw(wst)
        edges.append((u, v, w))
        seen.add((min(u, v), max(u, v)))
    extra = draw(st.integers(min_value=0, max_value=min(n, 40)))
    for _ in range(extra):
        u = draw(st.integers(min_value=1, max_value=n))
        v = draw(st.integers(min_value=1, max_value=n))
        if u == v:
            continue
        key = (min(u, v), max(u, v))
        if key in seen:
            continue
        seen.add(key)
        edges.append((u, v, draw(wst)))
    return _build_input(n, s, t, edges)


def inputs():
    return _gen()
