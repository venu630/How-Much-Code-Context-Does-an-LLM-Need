# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(H, W, D, A, qs):
    lines = ["%d %d %d" % (H, W, D)]
    for i in range(H):
        lines.append(" ".join(str(x) for x in A[i * W:(i + 1) * W]))
    lines.append(str(len(qs)))
    for l, r in qs:
        lines.append("%d %d" % (l, r))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 3 2\n1 4 3\n2 5 7\n8 9 6\n1\n4 8\n",
    "4 2 3\n3 7\n1 4\n5 2\n6 8\n2\n2 2\n2 2\n",
    "5 5 4\n13 25 7 15 17\n16 22 20 2 9\n14 11 12 1 19\n10 6 23 8 18\n3 21 5 24 4\n3\n13 13\n2 10\n13 13\n",
    "1 2 1\n2 1\n3\n1 2\n1 1\n2 2\n",
    "2 1 2\n1\n2\n2\n1 1\n2 2\n",
    _fmt(1, 200, 1, list(range(1, 201)), [(1, 200), (5, 100), (200, 200)]),
    _fmt(200, 1, 7, list(range(200, 0, -1)), [(1, 197), (3, 199), (8, 8)]),
    _fmt(10, 10, 50, list(range(1, 101)), [(1, 51), (50, 100), (100, 100)]),
    _fmt(14, 14, 3, [((i * 37) % 196) + 1 for i in range(196)], [(1, 196), (2, 194), (10, 10)]),
]


@st.composite
def _gen(draw):
    shape = draw(st.sampled_from(["small", "small", "medium", "line"]))
    if shape == "small":
        H = draw(st.integers(1, 4))
        W = draw(st.integers(1, 4))
    elif shape == "medium":
        H = draw(st.integers(1, 14))
        W = draw(st.integers(1, 14))
    else:
        if draw(st.booleans()):
            H, W = 1, draw(st.integers(2, 200))
        else:
            H, W = draw(st.integers(2, 200)), 1
    N = H * W
    if N < 2:
        W = 2
        N = H * W
    perm = draw(st.permutations(list(range(1, N + 1))))
    mode = draw(st.sampled_from(["half", "half", "any", "one"]))
    if mode == "half":
        D = draw(st.integers(1, max(1, N // 2)))
    elif mode == "any":
        D = draw(st.integers(1, N))
    else:
        D = 1
    valid = [i for i in range(N) if not (N - D <= i < D)]
    if not valid:
        D = 1
        valid = list(range(N))
    q = draw(st.integers(1, 15))
    qs = []
    for _ in range(q):
        l0 = draw(st.sampled_from(valid))
        kmax = (N - 1 - l0) // D
        k = draw(st.integers(0, kmax))
        qs.append((l0 + 1, l0 + k * D + 1))
    return _fmt(H, W, D, list(perm), qs)


def inputs():
    return _gen()
