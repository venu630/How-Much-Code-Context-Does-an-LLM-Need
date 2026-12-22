import hypothesis.strategies as st

MAXX = 2**31 - 2


def _build(n, qs):
    lines = [f"{n} {len(qs)}"]
    for qq in qs:
        lines.append(" ".join(map(str, qq)))
    return "\n".join(lines) + "\n"


def _big_example():
    n = 200
    qs = []
    for k in range(200):
        if k % 3 == 2:
            qs.append((1, (k * 37) % n))
        else:
            s = (k * 13) % n
            t = min(n - 1, s + (k * 7) % 50)
            qs.append((0, s, t, (k * 1000003) % (MAXX + 1)))
    return _build(n, qs)


EXAMPLES = [
    "3 5\n0 0 1 1\n0 1 2 3\n0 2 2 2\n1 0\n1 1\n",
    "1 3\n1 0\n0 0 0 5\n1 0\n",
    "1 1\n1 0\n",
    "1 1\n0 0 0 0\n",
    "5 4\n0 0 4 2147483646\n1 4\n0 2 2 0\n1 2\n",
    "8 8\n0 0 7 1\n0 3 3 9\n1 3\n1 0\n1 7\n0 0 0 4\n1 0\n1 3\n",
    "2 3\n1 1\n1 0\n0 1 1 7\n",
    _big_example(),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    qs = []
    for _ in range(q):
        if draw(st.booleans()):
            mode = draw(st.integers(0, 3))
            if mode == 0:
                s = t = draw(st.integers(0, n - 1))
            elif mode == 1:
                s, t = 0, n - 1
            else:
                a = draw(st.integers(0, n - 1))
                b = draw(st.integers(0, n - 1))
                s, t = min(a, b), max(a, b)
            x = draw(st.one_of(st.integers(0, MAXX), st.sampled_from([0, MAXX, 1]),
                               st.integers(0, 100)))
            qs.append((0, s, t, x))
        else:
            qs.append((1, draw(st.integers(0, n - 1))))
    return _build(n, qs)


def inputs():
    return _gen()
