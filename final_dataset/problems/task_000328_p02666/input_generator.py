import hypothesis.strategies as st


def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"


EXAMPLES = [
    "4\n2 1 -1 3\n",
    "2\n2 1\n",
    "2\n-1 -1\n",
    "2\n2 -1\n",
    "10\n2 6 9 -1 6 9 -1 -1 -1 -1\n",
    _fmt([-1] * 200),
    _fmt([i + 2 for i in range(199)] + [-1]),
    _fmt([i + 2 for i in range(199)] + [1]),
    _fmt([(i + 1) % 200 + 1 if i % 3 else -1 for i in range(200)]),
    "5\n2 3 1 5 -1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    prob = draw(st.sampled_from([0.0, 0.1, 0.3, 0.5, 0.8, 1.0]))
    mode = draw(st.sampled_from(["random", "chain", "local"]))
    thresh = int(prob * 100)
    p = []
    for i in range(1, n + 1):
        r = draw(st.integers(min_value=0, max_value=99))
        if r < thresh:
            p.append(-1)
            continue
        if mode == "chain":
            p.append(i + 1 if i < n else draw(st.integers(1, n - 1)))
        elif mode == "local":
            d = draw(st.integers(min_value=1, max_value=3))
            j = i + d if i + d <= n else max(1, i - d)
            if j == i:
                j = i + 1 if i < n else i - 1
            p.append(j)
        else:
            v = draw(st.integers(min_value=1, max_value=n - 1))
            if v >= i:
                v += 1
            p.append(v)
    return _fmt(p)


def inputs():
    return _gen()
