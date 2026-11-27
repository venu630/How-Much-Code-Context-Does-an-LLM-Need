import hypothesis.strategies as st

EXAMPLES = [
    "4 4 6\n",
    "5 4 3\n",
    "1 7 10\n",
    "1 3 3\n",
    "1 1 1\n",
    "1000000000 1 1000000000\n",
    "2 5 5\n",
    "1000000000 1000000000 1\n",
    "2 1 2\n",
    "1 1000000000 1000000000\n",
]

_val = st.one_of(
    st.integers(min_value=1, max_value=10),
    st.integers(min_value=1, max_value=10**9),
    st.sampled_from([1, 2, 10**9 - 1, 10**9]),
)


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.just(1), st.just(2), _val))
    a = draw(_val)
    mode = draw(st.sampled_from(["eq", "lt", "gt", "any"]))
    if mode == "eq":
        b = a
    elif mode == "lt" and a < 10**9:
        b = draw(st.integers(min_value=a + 1, max_value=10**9))
    elif mode == "gt" and a > 1:
        b = draw(st.integers(min_value=1, max_value=a - 1))
    else:
        b = draw(_val)
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
