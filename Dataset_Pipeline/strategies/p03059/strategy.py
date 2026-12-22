from hypothesis import strategies as st

EXAMPLES = [
    "3\n7 6 8\n",
    "2\n1 1\n",
    "2\n12 18\n",
    "3\n12 15 18\n",
    "5\n6 12 18 24 7\n",
    "4\n30 60 90 120\n",
    "2\n1000000000 1000000000\n",
    "3\n2 3 5\n",
    "6\n36 72 108 144 180 35\n",
    "2\n999999937 999999937\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(min_value=1, max_value=60), min_size=n, max_size=n))
    else:
        g = draw(st.sampled_from([2, 6, 12, 30, 36, 60, 210, 360, 2310, 97, 1024]))
        mults = draw(st.lists(st.integers(min_value=1, max_value=50), min_size=n, max_size=n))
        vals = [g * m for m in mults]
        if mode == 3:
            # introduce one or two outliers
            k = draw(st.integers(min_value=1, max_value=min(2, n)))
            for idx in range(k):
                pos = draw(st.integers(min_value=0, max_value=n - 1))
                vals[pos] = draw(st.integers(min_value=1, max_value=10**6))
    vals = [max(1, min(10**9, v)) for v in vals]
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
