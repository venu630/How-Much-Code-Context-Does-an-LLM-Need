import hypothesis.strategies as st

EXAMPLES = [
    "3\n1 0 1\n1\n1 3\n",
    "3\n1 0 1\n2\n1 1\n3 3\n",
    "3\n1 0 1\n2\n1 1\n2 3\n",
    "5\n0 1 0 1 0\n1\n1 5\n",
    "9\n0 1 0 1 1 1 0 1 0\n3\n1 4\n5 8\n6 7\n",
    "15\n1 1 0 0 0 0 0 0 1 0 1 1 1 0 0\n9\n4 10\n13 14\n1 7\n4 14\n9 11\n2 6\n7 8\n3 12\n7 13\n",
    "10\n0 0 0 1 0 0 1 1 1 0\n7\n1 4\n2 5\n1 3\n6 7\n9 9\n1 5\n7 9\n",
    "1\n0\n1\n1 1\n",
    "1\n1\n1\n1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["rand", "all0", "all1", "blocks"]))
    if mode == "rand":
        b = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    elif mode == "all0":
        b = [0] * n
    elif mode == "all1":
        b = [1] * n
    else:
        b = []
        cur = draw(st.integers(0, 1))
        while len(b) < n:
            k = draw(st.integers(1, 10))
            b.extend([cur] * k)
            cur ^= 1
        b = b[:n]
    total = n * (n + 1) // 2
    q = draw(st.integers(min_value=1, max_value=min(200, total)))
    imode = draw(st.sampled_from(["rand", "short", "long"]))
    seen = set()
    ivs = []
    attempts = 0
    while len(ivs) < q and attempts < q * 5:
        attempts += 1
        l = draw(st.integers(1, n))
        if imode == "short":
            r = draw(st.integers(l, min(n, l + 3)))
        elif imode == "long":
            r = draw(st.integers(max(l, n - 5), n))
        else:
            r = draw(st.integers(l, n))
        if (l, r) not in seen:
            seen.add((l, r))
            ivs.append((l, r))
    if not ivs:
        ivs = [(1, n)]
    lines = [str(n), " ".join(map(str, b)), str(len(ivs))]
    lines += ["%d %d" % p for p in ivs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
