import hypothesis.strategies as st

EXAMPLES = [
    "10 3\n1\n5\n4\n3\n8\n6\n9\n7\n2\n4\n",
    "6 2\n5\n7\n3\n3\n3\n3\n",
    "1 0\n0\n",
    "2 0\n5\n5\n",
    "2 0\n0\n300000\n",
    "3 300000\n0\n300000\n150000\n",
    "5 1\n0\n2\n4\n6\n8\n",
    "8 1\n1\n10\n2\n11\n3\n12\n4\n13\n",
    "200 0\n" + "".join(f"{i % 3}\n" for i in range(200)),
    "200 5\n" + "".join(f"{(i * 37) % 50}\n" for i in range(200)),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(2, 40), st.integers(2, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.integers(0, 20))
        k = draw(st.integers(0, 5))
    elif mode == 1:
        hi = draw(st.integers(0, 1000))
        k = draw(st.integers(0, 100))
    elif mode == 2:
        hi = 300000
        k = draw(st.integers(0, 300000))
    else:
        hi = draw(st.integers(0, 300000))
        k = draw(st.sampled_from([0, 1, 300000, hi]))
    a = draw(st.lists(st.integers(0, hi), min_size=n, max_size=n))
    return f"{n} {k}\n" + "".join(f"{x}\n" for x in a)


def inputs():
    return _gen()
