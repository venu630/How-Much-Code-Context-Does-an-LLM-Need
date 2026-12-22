# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 5\n1 2 3 2 1\n2 1 5\n3 2 3\n1 3 1\n2 2 4\n3 1 3\n",
    "1 1\n0\n2 1 1\n",
    "1 4\n1000000000\n3 1 1000000000\n3 1 0\n1 1 0\n3 1 1\n",
    "3 6\n5 5 5\n3 1 5\n3 2 6\n1 2 7\n3 1 6\n2 1 3\n3 3 7\n",
    "4 5\n0 0 0 0\n3 1 0\n3 4 1\n1 4 1\n3 1 1\n2 2 3\n",
    "8 8\n1 9 2 8 3 7 4 6\n2 1 8\n2 3 3\n3 5 7\n3 8 7\n1 8 100\n3 1 50\n2 7 8\n3 2 9\n",
    "6 4\n1000000000 0 1000000000 0 1000000000 0\n3 2 1000000000\n3 6 1\n2 2 2\n2 1 6\n",
]


def _val():
    return st.one_of(
        st.integers(0, 5),
        st.integers(0, 100),
        st.integers(0, 10**9),
        st.sampled_from([0, 10**9]),
    )


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    q = draw(st.integers(1, 200))
    small = draw(st.booleans())
    vs = st.integers(0, 10) if small else _val()
    a = [draw(vs) for _ in range(n)]
    cur = list(a)
    lines = ["%d %d" % (n, q), " ".join(map(str, a))]
    for _ in range(q):
        t = draw(st.integers(1, 3))
        if t == 1:
            x = draw(st.integers(1, n))
            v = draw(vs)
            cur[x - 1] = v
            lines.append("1 %d %d" % (x, v))
        elif t == 2:
            l = draw(st.integers(1, n))
            r = draw(st.integers(l, n))
            lines.append("2 %d %d" % (l, r))
        else:
            x = draw(st.integers(1, n))
            mode = draw(st.integers(0, 2))
            if mode == 0:
                v = cur[draw(st.integers(0, n - 1))]
            elif mode == 1:
                v = min(10**9, max(cur) + draw(st.integers(0, 3)))
            else:
                v = draw(vs)
            lines.append("3 %d %d" % (x, v))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
