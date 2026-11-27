# MASK_UNREACHABLE
from hypothesis import strategies as st
from collections import deque

CAP = 4000


def _simulate(n, adj):
    edge = set()
    for u in range(1, n + 1):
        for v in adj[u]:
            edge.add((u, v))
    que = deque([(1, 0)])
    r = [10**12] * n
    pops = 0
    while que:
        pops += 1
        if pops > CAP:
            return False
        node = que.popleft()
        dis = min(node[1], r[node[0] - 1])
        r[node[0] - 1] = dis
        for t in range(1, n + 1):
            if (node[0], t) in edge and r[t - 1] == 10**12:
                que.append((t, dis + 1))
    return True


def _fmt(n, adj):
    lines = [str(n)]
    for u in range(1, n + 1):
        lines.append(" ".join(map(str, [u, len(adj[u])] + adj[u])))
    return "\n".join(lines) + "\n"


def _make_safe(n, adj):
    if _simulate(n, adj):
        return adj
    seen = set()
    new = {u: [] for u in range(1, n + 1)}
    for u in range(1, n + 1):
        for v in adj[u]:
            if v == 1 or v in seen:
                continue
            seen.add(v)
            new[u].append(v)
    return new


def _chain(n):
    adj = {u: ([u + 1] if u < n else []) for u in range(1, n + 1)}
    return _fmt(n, adj)


def _star(n):
    adj = {u: [] for u in range(1, n + 1)}
    adj[1] = list(range(2, n + 1))
    return _fmt(n, adj)


def _complete(n):
    adj = {u: [v for v in range(1, n + 1) if v != u] for u in range(1, n + 1)}
    return _fmt(n, adj)


EXAMPLES = [
    "4\n1 2 2 4\n2 1 4\n3 0\n4 1 3\n",
    "1\n1 0\n",
    "1\n1 1 1\n",
    "3\n1 0\n2 1 3\n3 1 1\n",
    _chain(100),
    _star(100),
    _complete(10),
    "5\n1 1 5\n2 1 1\n3 2 4 2\n4 0\n5 2 5 3\n",
]


@st.composite
def _graph(draw):
    n = draw(st.integers(1, 100))
    mode = draw(st.sampled_from(["random", "sparse", "chain", "tree", "empty", "dense_small"]))
    adj = {u: [] for u in range(1, n + 1)}
    if mode == "random":
        for u in range(1, n + 1):
            k = draw(st.integers(0, min(n, 6)))
            adj[u] = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
    elif mode == "sparse":
        for u in range(1, n + 1):
            k = draw(st.integers(0, min(n, 2)))
            adj[u] = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
    elif mode == "chain":
        perm = draw(st.permutations(list(range(1, n + 1))))
        for i in range(len(perm) - 1):
            adj[perm[i]].append(perm[i + 1])
    elif mode == "tree":
        for v in range(2, n + 1):
            p = draw(st.integers(1, v - 1))
            if draw(st.booleans()):
                adj[p].append(v)
            else:
                adj[v].append(p)
    elif mode == "empty":
        pass
    else:
        n = min(n, 12)
        adj = {u: [] for u in range(1, n + 1)}
        for u in range(1, n + 1):
            adj[u] = draw(st.lists(st.integers(1, n), max_size=n, unique=True))
    for u in adj:
        adj[u] = sorted(adj[u]) if draw(st.booleans()) else adj[u]
    adj = _make_safe(n, adj)
    return _fmt(n, adj)


def inputs():
    return _graph()
