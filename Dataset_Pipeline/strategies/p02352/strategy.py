# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, qs):
    lines = ["%d %d" % (n, len(qs))]
    for qq in qs:
        lines.append(" ".join(str(v) for v in qq))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "6 7\n0 1 3 1\n0 2 4 -2\n1 0 5\n1 0 1\n0 3 5 3\n1 3 4\n1 0 5\n",
    "1 1\n0 0 0 5\n",
    "1 1\n1 0 0\n",
    "1 3\n0 0 0 -1000\n0 0 0 1000\n1 0 0\n",
    "8 6\n0 0 7 1000\n0 3 4 -1000\n1 0 7\n0 1 6 -1000\n1 2 5\n1 7 7\n",
    "100000 4\n0 0 99999 -1000\n0 50000 50001 1000\n1 49999 50002\n1 0 99999\n",
    "5 8\n0 0 0 -3\n0 4 4 -7\n0 1 3 2\n1 0 4\n1 1 3\n0 2 2 -10\n1 0 4\n1 4 4\n",
    "9 5\n0 1 8 -1\n0 0 7 -2\n0 3 5 7\n1 0 8\n1 2 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(1, 10),
        st.integers(1, 200),
        st.sampled_from([1, 2, 3, 4, 7, 8, 9, 15, 16, 17, 31, 32, 33, 64, 100000, 65536, 65537]),
    ))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    add_prob = draw(st.sampled_from([0.5, 0.7, 0.9, 1.0]))
    qs = []
    for _ in range(q):
        is_add = draw(st.integers(0, 99)) < int(add_prob * 100)
        mode = draw(st.integers(0, 3))
        if mode == 0:
            s, t = 0, n - 1
        elif mode == 1:
            s = draw(st.integers(0, n - 1))
            t = s
        else:
            a = draw(st.integers(0, n - 1))
            b = draw(st.integers(0, n - 1))
            s, t = min(a, b), max(a, b)
        if is_add:
            x = draw(st.one_of(st.integers(-1000, 1000), st.sampled_from([-1000, 1000, 0, -1, 1])))
            qs.append((0, s, t, x))
        else:
            qs.append((1, s, t))
    return _fmt(n, qs)


def inputs():
    return _gen()
