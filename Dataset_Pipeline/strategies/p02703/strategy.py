# MASK_UNREACHABLE
from hypothesis import strategies as st


EXAMPLES = [
    "3 2 1\n1 2 1 2\n1 3 2 4\n1 11\n1 2\n2 5\n",
    "4 4 1\n1 2 1 5\n1 3 4 4\n2 4 2 2\n3 4 1 1\n3 1\n3 1\n5 2\n6 4\n",
    "6 5 1\n1 2 1 1\n1 3 2 1\n2 4 5 1\n3 5 11 1\n1 6 50 1\n1 10000\n1 3000\n1 700\n1 100\n1 1\n100 1\n",
    "4 6 1000000000\n1 2 50 1\n1 3 50 5\n1 4 50 7\n2 3 50 2\n2 4 50 4\n3 4 50 3\n10 2\n4 4\n5 5\n7 7\n",
    "2 1 0\n1 2 1 1\n1 1000000000\n1 1\n",
    "50 49 0\n"
    + "".join("%d %d 1 1000000000\n" % (i, i + 1) for i in range(1, 50))
    + "".join("1 1000000000\n" for _ in range(50)),
    "2 1 0\n1 2 50 1000000000\n1000000000 1000000000\n1000000000 1000000000\n",
    "5 10 3\n"
    + "".join("%d %d %d %d\n" % (u, v, (u * v) % 7 + 1, (u + v) * 3)
              for u in range(1, 6) for v in range(u + 1, 6))
    + "2 5\n1 100\n3 1\n1 1\n4 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 15))
    edges = set()
    for v in range(2, n + 1):
        p = draw(st.integers(1, v - 1))
        edges.add((p, v))
    all_pairs = [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1)]
    remaining = [e for e in all_pairs if e not in edges]
    max_extra = min(len(remaining), 25 - (n - 1)) if 25 - (n - 1) > 0 else 0
    max_extra = max(0, min(max_extra, 10))
    k = draw(st.integers(0, max_extra))
    if k > 0:
        extra = draw(st.lists(st.sampled_from(remaining), min_size=k, max_size=k, unique=True))
        for e in extra:
            edges.add(e)
    edges = sorted(edges)
    edges = draw(st.permutations(edges))
    m = len(edges)
    amax = 50 if m <= 4 else 8
    big = st.one_of(st.integers(1, 10), st.integers(1, 10**9), st.just(10**9))
    s = draw(st.one_of(st.just(0), st.integers(0, 20), st.integers(0, 10**9), st.just(10**9)))
    lines = ["%d %d %d" % (n, m, s)]
    for (u, v) in edges:
        a = draw(st.integers(1, amax))
        b = draw(big)
        lines.append("%d %d %d %d" % (u, v, a, b))
    for _ in range(n):
        c = draw(st.one_of(st.integers(1, 10), st.integers(1, 10**9)))
        d = draw(big)
        lines.append("%d %d" % (c, d))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
