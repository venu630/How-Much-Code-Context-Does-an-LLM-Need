from hypothesis import strategies as st


def _fmt(s):
    return f"{len(s)}\n{s}\n"


EXAMPLES = [
    _fmt("011"),
    _fmt("0"),
    _fmt("1"),
    _fmt("000000"),
    _fmt("1000"),
    _fmt("0001"),
    _fmt("11"),
    _fmt("1" * 200),
    _fmt("10" * 100),
    _fmt("0" * 199 + "1"),
]


@st.composite
def _inputs(draw):
    mode = draw(st.integers(min_value=0, max_value=5))
    n = draw(st.integers(min_value=1, max_value=200))
    if mode == 0:
        # all zeros
        s = "0" * n
    elif mode == 1:
        # exactly one '1'
        pos = draw(st.integers(min_value=0, max_value=n - 1))
        s = "0" * pos + "1" + "0" * (n - pos - 1)
    elif mode == 2:
        # all ones
        s = "1" * n
    elif mode == 3:
        # small n random
        n = draw(st.integers(min_value=1, max_value=8))
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    else:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    return _fmt(s)


def inputs():
    return _inputs()
