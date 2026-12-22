import hypothesis.strategies as st


def _fmt(n, m, s):
    return f"{n} {m}\n{s}\n"


EXAMPLES = [
    _fmt(9, 3, "0001000100"),
    _fmt(5, 4, "011110"),
    _fmt(6, 6, "0101010"),
    _fmt(1, 1, "00"),
    _fmt(1, 100000, "00"),
    _fmt(10, 2, "00000000000"),
    _fmt(12, 3, "0010010010010"),
    _fmt(100, 7, "0" + ("0010110" * 15)[:98] + "00"),
    _fmt(80, 1, "0" * 81),
    _fmt(60, 5, "0" + "1" * 4 + "0" + "1" * 54 + "0"),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        m = draw(st.integers(min_value=1, max_value=5))
    elif mode == 1:
        m = draw(st.integers(min_value=1, max_value=max(1, n)))
    elif mode == 2:
        m = draw(st.integers(min_value=1, max_value=12))
    else:
        m = draw(st.integers(min_value=1, max_value=100000))
    p = draw(st.sampled_from([0, 10, 25, 40, 60, 85]))
    mids = draw(
        st.lists(
            st.integers(min_value=0, max_value=99),
            min_size=n - 1,
            max_size=n - 1,
        )
    )
    s = "0" + "".join("1" if x < p else "0" for x in mids) + "0"
    if n == 0:
        s = "0"
    s = s[: n + 1]
    return _fmt(n, m, s)


def inputs():
    return _gen()
