from hypothesis import strategies as st

MOD = 998244353


def _fmt(a, b):
    return "%d %d\n%s\n%s\n" % (
        len(a), len(b),
        " ".join(map(str, a)),
        " ".join(map(str, b)),
    )


EXAMPLES = [
    "4 5\n1 2 3 4\n5 6 7 8 9\n",
    "1 1\n10000000\n10000000\n",
    "1 1\n0\n0\n",
    "1 1\n998244352\n998244352\n",
    _fmt([998244352] * 200, [998244352] * 200),
    _fmt(list(range(1, 201)), [1]),
    _fmt([0] * 7, [1, 2, 3]),
    _fmt([(i * 123456789) % MOD for i in range(150)],
         [(i * 987654321 + 7) % MOD for i in range(129)]),
    _fmt([1] * 64, [1] * 65),
]


@st.composite
def _gen(draw):
    size = st.one_of(
        st.integers(1, 5),
        st.sampled_from([1, 2, 3, 4, 7, 8, 9, 15, 16, 17, 31, 32, 33, 63, 64, 65, 127, 128, 129]),
        st.integers(1, 200),
    )
    n = draw(size)
    m = draw(size)
    mode = draw(st.sampled_from(["small", "full", "edge", "mixed"]))
    if mode == "small":
        val = st.integers(0, 10)
    elif mode == "full":
        val = st.integers(0, MOD - 1)
    elif mode == "edge":
        val = st.sampled_from([0, 1, MOD - 1, MOD - 2, MOD // 2])
    else:
        val = st.one_of(st.integers(0, 10), st.integers(0, MOD - 1),
                        st.sampled_from([0, 1, MOD - 1]))
    a = draw(st.lists(val, min_size=n, max_size=n))
    b = draw(st.lists(val, min_size=m, max_size=m))
    return _fmt(a, b)


def inputs():
    return _gen()
