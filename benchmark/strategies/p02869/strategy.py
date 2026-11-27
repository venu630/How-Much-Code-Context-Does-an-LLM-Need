import hypothesis.strategies as st

EXAMPLES = [
    "1 1\n",
    "3 3\n",
    "3 2\n",
    "2 1\n",
    "2 2\n",
    "200 100\n",
    "200 101\n",
    "199 100\n",
    "1 1000000000\n",
    "150 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=300))
    lim = (n + 1) // 2  # feasible iff K <= lim
    mode = draw(st.integers(min_value=0, max_value=5))
    if mode <= 2:
        k = draw(st.integers(min_value=1, max_value=max(1, lim)))
    elif mode == 3:
        k = draw(st.sampled_from([max(1, lim), lim + 1, max(1, lim - 1)]))
    elif mode == 4:
        k = draw(st.integers(min_value=lim + 1, max_value=lim + 50))
    else:
        k = draw(st.integers(min_value=1, max_value=10**9))
    k = max(1, min(k, 10**9))
    return "%d %d\n" % (n, k)


def inputs():
    return _gen()
