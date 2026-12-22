from hypothesis import strategies as st

EXAMPLES = [
    "2 1\n1 2\n",
    "3 2\n1 2\n2 3\n",
    "3 3\n1 2\n2 3\n1 3\n",
    "4 4\n1 2\n2 3\n3 4\n4 1\n",
    "4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    "5 4\n1 2\n1 3\n1 4\n1 5\n",
    "5 6\n1 2\n2 3\n3 1\n3 4\n4 5\n5 3\n",
    "6 6\n1 2\n2 3\n3 4\n4 5\n5 6\n6 1\n",
    "7 6\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 60))
    maxm = n * (n - 1) // 2
    # spanning tree
    edges = set()
    for i in range(2, n + 1):
        p = draw(st.integers(1, i - 1))
        edges.add((p, i))
    # extra edges
    budget = min(maxm, 160) - len(edges)
    if budget > 0:
        k = draw(st.integers(0, budget))
        if k > 0:
            pairs = draw(st.lists(
                st.tuples(st.integers(1, n), st.integers(1, n)),
                min_size=0, max_size=k))
            for u, v in pairs:
                if u == v:
                    continue
                if u > v:
                    u, v = v, u
                edges.add((u, v))
    want_even = draw(st.integers(0, 9)) < 8
    if want_even and len(edges) % 2 == 1:
        # try to add a non-edge, else remove a non-tree edge
        added = False
        if len(edges) < maxm and len(edges) < 170:
            for u in range(1, n + 1):
                for v in range(u + 1, n + 1):
                    if (u, v) not in edges:
                        edges.add((u, v))
                        added = True
                        break
                if added:
                    break
        if not added and len(edges) > n - 1:
            # remove an edge while keeping connectivity: rebuild check
            for e in sorted(edges):
                cand = edges - {e}
                # connectivity check
                adj = {i: [] for i in range(1, n + 1)}
                for a, b in cand:
                    adj[a].append(b)
                    adj[b].append(a)
                seen = {1}
                stack = [1]
                while stack:
                    x = stack.pop()
                    for y in adj[x]:
                        if y not in seen:
                            seen.add(y)
                            stack.append(y)
                if len(seen) == n:
                    edges = cand
                    break
    perm = draw(st.permutations(list(range(1, n + 1))))
    elist = []
    for u, v in edges:
        a, b = perm[u - 1], perm[v - 1]
        if draw(st.booleans()):
            a, b = b, a
        elist.append((a, b))
    elist = draw(st.permutations(elist))
    lines = [f"{n} {len(elist)}"] + [f"{a} {b}" for a, b in elist]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
