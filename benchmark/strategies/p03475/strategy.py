import hypothesis.strategies as st


@st.composite
def _station(draw, small_s):
    c = draw(st.integers(1, 100))
    f = draw(st.integers(1, 10))
    if small_s:
        # Small S, so the running time is usually already >= S.
        # That exercises both the k != 0 and the k == 0 branches.
        m = draw(st.integers(1, max(1, 30 // f)))
    else:
        m = draw(st.one_of(
            st.integers(1, 100000 // f),
            st.integers(1, 50),
        ))
    s = f * m
    return (c, s, f)


@st.composite
def _inputs(draw):
    n = draw(st.one_of(
        st.integers(1, 5),
        st.integers(1, 30),
        st.integers(100, 200),
    ))
    mode = draw(st.sampled_from(["small", "mixed", "big"]))
    rows = []
    for _ in range(n - 1):
        if mode == "small":
            small = True
        elif mode == "big":
            small = False
        else:
            small = draw(st.booleans())
        rows.append(draw(_station(small)))
    lines = [str(n)] + ["%d %d %d" % r for r in rows]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()


def _big_example():
    rows = []
    for i in range(199):
        f = (i % 10) + 1
        s = f * ((i % 3) + 1)
        c = (i * 37) % 100 + 1
        rows.append("%d %d %d" % (c, s, f))
    return "200\n" + "\n".join(rows) + "\n"


EXAMPLES = [
    "3\n6 5 1\n1 10 1\n",
    "4\n12 24 6\n52 16 4\n99 2 2\n",
    "4\n12 13 1\n44 17 17\n66 4096 64\n".replace("17 17", "17 1").replace("4096 64", "4096 8"),
    "1\n",
    "2\n100 100000 10\n",
    "5\n3 7 7\n5 7 7\n1 9 9\n2 10 10\n4 4 4\n",
    "6\n1 1 1\n1 2 2\n1 3 3\n1 4 4\n1 5 5\n",
    _big_example(),
]
