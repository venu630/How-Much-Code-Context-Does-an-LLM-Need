import hypothesis.strategies as st

MAXX = 2**31 - 2


def _fix(n, qq):
    # reference crashes on update of exactly [0,0] when n > 1
    if qq[0] == 0 and qq[1] == 0 and qq[2] == 0 and n > 1:
        return (0, 0, 1, qq[3])
    return qq


def _fmt(n, qs):
    lines = [f"{n} {len(qs)}"]
    for qq in qs:
        qq = _fix(n, qq)
        lines.append(" ".join(map(str, qq)))
    return "\n".join(lines) + "\n"


def _ex_big():
    n = 200
    qs = []
    for i in range(150):
        s = (i * 37) % n
        t = min(n - 1, s + (i * 13) % 60)
        if i % 3 == 2:
            qs.append((1, s, t))
        else:
            qs.append((0, s, t, (i * 1234567) % (MAXX + 1)))
    return _fmt(n, qs)


def _ex_pow2():
    n = 16
    qs = [(0, 0, 15, 7), (1, 0, 15), (0, 3, 8, 2), (1, 0, 3), (1, 9, 15),
          (0, 8, 15, 0), (1, 0, 15), (0, 0, 1, MAXX), (1, 0, 0), (0, 5, 5, 1), (1, 4, 6)]
    return _fmt(n, qs)


EXAMPLES = [
    "3 5\n0 0 1 1\n0 1 2 3\n0 2 2 2\n1 0 2\n1 1 2\n",
    "1 3\n1 0 0\n0 0 0 5\n1 0 0\n",
    "1 1\n0 0 0 0\n",
    "2 4\n0 0 1 3\n1 0 0\n0 1 1 1\n1 0 1\n",
    _ex_pow2(),
    _ex_big(),
    "5 6\n0 0 4 2147483646\n1 0 4\n0 2 2 0\n1 0 4\n0 0 4 10\n1 1 3\n",
    "7 1\n1 0 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(1, 8),
        st.sampled_from([1, 2, 4, 8, 16, 32, 64, 128, 3, 5, 9, 17, 33, 65, 129]),
        st.integers(1, 200),
    ))
    q = draw(st.integers(1, 200))
    upd_prob = draw(st.sampled_from([0.3, 0.5, 0.7, 0.9]))
    xs = st.one_of(
        st.integers(0, 10),
        st.just(0),
        st.just(MAXX),
        st.integers(0, MAXX),
    )
    qs = []
    for _ in range(q):
        s = draw(st.integers(0, n - 1))
        mode = draw(st.integers(0, 3))
        if mode == 0:
            t = s
        elif mode == 1:
            s = 0
            t = n - 1
        else:
            t = draw(st.integers(s, n - 1))
        r = draw(st.integers(0, 99))
        if r < upd_prob * 100:
            qs.append((0, s, t, draw(xs)))
        else:
            qs.append((1, s, t))
    return _fmt(n, qs)


def inputs():
    return _gen()
