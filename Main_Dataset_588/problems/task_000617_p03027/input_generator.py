from hypothesis import strategies as st

MOD = 1000003
MAXV = 1000002

EXAMPLES = [
    "2\n7 2 4\n12345 67890 2019\n",
    "1\n1 1 1\n",
    "1\n0 5 10\n",
    "1\n5 0 1000000000\n",
    "1\n3 7 1000003\n",
    "1\n3 7 1000002\n",
    "4\n1000002 1000002 1000000000\n1000002 1000002 1000002\n1 1000002 2\n1000002 1 1\n",
    "5\n1 1 1000002\n2 1 1000002\n0 0 1\n1 0 1\n1000002 0 999999999\n",
    "3\n500000 3 500004\n999999 2 7\n123456 654321 999999\n",
]


def _x():
    return st.one_of(
        st.integers(1, MAXV),
        st.integers(1, MAXV),
        st.integers(1, MAXV),
        st.sampled_from([0, 1, 2, MAXV, MAXV - 1]),
        st.integers(0, 20),
    )


def _d():
    return st.one_of(
        st.integers(1, MAXV),
        st.integers(1, MAXV),
        st.just(0),
        st.sampled_from([1, 2, MAXV, MAXV - 1]),
        st.integers(0, 20),
    )


def _n():
    return st.one_of(
        st.integers(1, MAXV),
        st.integers(1, 100),
        st.integers(1, 10**9),
        st.sampled_from([1, MAXV, MOD, MOD + 1, 10**9, MAXV - 1]),
        st.integers(MOD, 10**9),
    )


@st.composite
def _gen(draw):
    q = draw(st.integers(1, 200))
    lines = [str(q)]
    for _ in range(q):
        x = draw(_x())
        d = draw(_d())
        n = draw(_n())
        lines.append(f"{x} {d} {n}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
