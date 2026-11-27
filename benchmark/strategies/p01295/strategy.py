# MASK_UNREACHABLE
from hypothesis import strategies as st


def _boundaries():
    # positions where numbers of a new digit length begin
    res = []
    pos = 1
    for i in range(10):
        nxt = pos + (i + 1) * 9 * 10 ** i
        for d in (-2, -1, 0, 1, 2):
            for p in (pos + d, nxt + d):
                if 1 <= p <= 10 ** 9:
                    res.append(p)
        pos = nxt
    return sorted(set(res))


_B = _boundaries()

EXAMPLES = [
    "4 5\n6 7\n0 0\n",
    "1 1\n0 0\n",
    "1000000000 100\n0 0\n",
    "9 2\n10 3\n189 5\n190 4\n0 0\n",
    "2889 100\n2890 1\n38889 50\n0 0\n",
    "1 100\n999999999 100\n123456789 37\n0 0\n",
    "788888889 100\n788888888 10\n788888890 3\n0 0\n",
    "11 1\n12 1\n13 1\n100 100\n0 0\n",
]


def _n():
    return st.one_of(
        st.sampled_from(_B),
        st.integers(1, 200),
        st.integers(1, 10 ** 9),
        st.integers(10 ** 9 - 1000, 10 ** 9),
    )


def _k():
    return st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 99, 100]))


@st.composite
def _gen(draw):
    m = draw(st.integers(1, 10))
    lines = []
    for _ in range(m):
        lines.append("%d %d" % (draw(_n()), draw(_k())))
    lines.append("0 0")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
