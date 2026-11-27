import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _clique_pairs(vs):
    return [(a, b) for a, b in itertools.combinations(vs, 2)]


EXAMPLES = [
    "5 5\n1 2\n1 3\n3 4\n3 5\n4 5\n",
    "5 1\n1 2\n",
    "4 3\n1 2\n1 3\n2 3\n",
    "10 39\n7 2\n7 1\n5 6\n5 8\n9 10\n2 8\n8 7\n3 10\n10 1\n8 10\n2 3\n7 4\n3 9\n4 10\n3 4\n6 1\n6 7\n9 5\n9 7\n6 9\n9 4\n4 6\n7 5\n8 3\n2 5\n9 2\n10 7\n8 6\n8 9\n7 3\n5 3\n4 5\n6 3\n2 10\n5 10\n4 2\n6 2\n8 4\n10 6\n",
    "2 0\n",
    "2 1\n1 2\n",
    "3 0\n",
    _fmt(40, _clique_pairs(range(1, 41))),
    _fmt(50, _clique_pairs(range(1, 26)) + _clique_pairs(range(26, 51))),
    _fmt(31, _clique_pairs(range(1, 11)) + _clique_pairs(range(11, 32))),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=45))
    mode = draw(st.sampled_from(["bip", "bip", "bip", "random", "dense"]))
    pairs = list(itertools.combinations(range(1, n + 1), 2))
    edges = []
    if mode == "bip":
        side = draw(st.lists(st.booleans(), min_size=n, max_size=n))
        p = draw(st.sampled_from([0.0, 0.1, 0.5, 0.9, 1.0]))
        for a, b in pairs:
            if side[a - 1] == side[b - 1]:
                edges.append((a, b))
            else:
                if p == 1.0:
                    edges.append((a, b))
                elif p > 0.0:
                    if draw(st.integers(0, 99)) < int(p * 100):
                        edges.append((a, b))
    elif mode == "random":
        mask = draw(st.lists(st.booleans(), min_size=len(pairs), max_size=len(pairs)))
        edges = [e for e, m in zip(pairs, mask) if m]
    else:
        # dense: complete minus a few edges
        k = draw(st.integers(0, min(len(pairs), 10)))
        remove = set(draw(st.lists(st.integers(0, len(pairs) - 1), min_size=k, max_size=k)))
        edges = [e for i, e in enumerate(pairs) if i not in remove]
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    edges = [(b, a) if f else (a, b) for (a, b), f in zip(edges, flips)]
    if edges:
        edges = draw(st.permutations(edges))
    return _fmt(n, list(edges))


def inputs():
    return _gen()
