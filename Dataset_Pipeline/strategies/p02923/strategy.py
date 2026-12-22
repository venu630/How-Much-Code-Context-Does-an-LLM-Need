import hypothesis.strategies as st

EXAMPLES = [
    "5\n10 4 8 7 3\n",
    "7\n4 4 5 6 6 5 5\n",
    "4\n1 2 3 4\n",
    "1\n1\n",
    "2\n5 5\n",
    "2\n1 1000000000\n",
    "2\n1000000000 1\n",
    "200\n" + " ".join(str(1000000000 - i) for i in range(200)) + "\n",
    "200\n" + " ".join(["7"] * 200) + "\n",
    "200\n" + " ".join(str(1 + (i % 2)) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=10),
        st.integers(min_value=2, max_value=200),
        st.just(1),
        st.just(200),
    ))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 2:
        vals = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)), reverse=True)
    elif mode == 3:
        vals = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)))
    else:
        # mix of non-increasing runs separated by jumps up
        vals = []
        cur = draw(st.integers(1, 10**9))
        for _ in range(n):
            vals.append(cur)
            if draw(st.booleans()):
                cur = draw(st.integers(1, cur))
            else:
                cur = draw(st.integers(cur, 10**9))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
