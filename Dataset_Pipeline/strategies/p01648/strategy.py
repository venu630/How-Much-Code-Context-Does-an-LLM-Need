# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(datasets):
    out = []
    for n, edges in datasets:
        out.append(f"{n} {len(edges)}")
        for a, b, c in edges:
            out.append(f"{a} {b} {c}")
    out.append("0 0")
    return "\n".join(out) + "\n"


@st.composite
def _dataset(draw):
    n = 2 * draw(st.integers(1, 20))
    maxc = draw(st.sampled_from([1, 3, 10, 1000]))
    cost = st.integers(1, maxc)
    pairs = set()
    edges = []
    for i in range(2, n + 1):
        p = draw(st.integers(1, i - 1))
        pairs.add((p, i))
    total_possible = n * (n - 1) // 2
    extra_target = draw(st.integers(0, min(60, total_possible - (n - 1))))
    if extra_target > 0:
        cand = draw(st.lists(
            st.tuples(st.integers(1, n), st.integers(1, n)),
            max_size=extra_target * 2))
        for a, b in cand:
            if a == b:
                continue
            key = (min(a, b), max(a, b))
            if key in pairs:
                continue
            pairs.add(key)
            if len(pairs) >= (n - 1) + extra_target:
                break
    plist = sorted(pairs)
    for a, b in plist:
        c = draw(cost)
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b, c))
    edges = draw(st.permutations(edges))
    return (n, list(edges))


@st.composite
def _input(draw):
    k = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(k)]
    return _fmt(ds)


def inputs():
    return _input()


EXAMPLES = [
    "2 1\n1 2 5\n4 6\n1 2 1\n1 3 2\n1 4 3\n2 3 4\n2 4 5\n3 4 6\n8 17\n1 4 767\n3 1 609\n8 3 426\n6 5 972\n8 1 607\n6 4 51\n5 1 683\n3 6 451\n3 4 630\n8 7 912\n3 7 43\n4 7 421\n3 5 582\n8 4 538\n5 7 832\n1 6 345\n8 2 608\n0 0\n",
    "2 1\n2 1 1\n0 0\n",
    "2 1\n1 2 1000\n0 0\n",
    _fmt([(200, [(i, i + 1, (i * 37) % 1000 + 1) for i in range(1, 200)])]),
    _fmt([(6, [(a, b, 7) for a in range(1, 7) for b in range(a + 1, 7)])]),
    _fmt([(10, [(a, b, (a * 13 + b * 7) % 1000 + 1) for a in range(1, 11) for b in range(a + 1, 11)])]),
    _fmt([(4, [(1, 2, 1), (2, 3, 1), (3, 4, 1000)]), (2, [(1, 2, 3)])]),
    _fmt([(100, [(1, i, (i * 11) % 5 + 1) for i in range(2, 101)])]),
]
