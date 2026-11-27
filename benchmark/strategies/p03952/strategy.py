import hypothesis.strategies as st

EXAMPLES = [
    "4 4\n",
    "2 1\n",
    "2 2\n",
    "2 3\n",
    "3 1\n",
    "3 5\n",
    "5 6\n",
    "200 1\n",
    "200 399\n",
    "150 150\n",
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    x = draw(st.one_of(
        st.sampled_from([1, 2, n, n + 1, 2 * n - 1, max(1, n - 1)]),
        st.integers(1, 2 * n - 1),
    ))
    x = min(max(x, 1), 2 * n - 1)
    return f"{n} {x}\n"

def inputs():
    return _gen()
