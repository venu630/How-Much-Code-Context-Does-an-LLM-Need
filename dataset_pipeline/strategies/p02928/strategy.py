import hypothesis.strategies as st

EXAMPLES = [
    "2 2\n2 1\n",
    "3 5\n1 1 1\n",
    "10 998244353\n10 9 8 7 5 6 3 4 2 1\n",
    "1 1\n1\n",
    "1 1000000000\n2000\n",
    "5 1\n5 4 3 2 1\n",
    "5 1000000000\n1 2 3 4 5\n",
    "6 1000000000\n2000 1 2000 1 1000 1000\n",
    "200 1000000000\n" + " ".join(str(2000 - i) for i in range(200)) + "\n",
    "200 999999999\n" + " ".join(str((i * 37) % 2000 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([10**9, 10**9 - 1, 10**9 + 7 - 10**9, 2]),
    ))
    hi = draw(st.sampled_from([1, 2, 5, 50, 2000]))
    a = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
