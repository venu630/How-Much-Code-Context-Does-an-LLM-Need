from hypothesis import strategies as st

EXAMPLES = [
    "5\n6\n8\n1\n2\n3\n",
    "6\n3\n1\n4\n1\n5\n9\n",
    "3\n5\n5\n1\n",
    "2\n1\n1000000000\n",
    "2\n7\n7\n",
    "4\n1\n1\n1\n1\n",
    "7\n1000000000\n1\n500000000\n2\n999999999\n3\n4\n",
    "200\n" + "".join(f"{(i * 7919) % 1000000000 + 1}\n" for i in range(200)),
    "5\n1\n2\n100\n101\n102\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 200)))
    mode = draw(st.sampled_from(["small", "big", "mixed"]))
    if mode == "small":
        val = st.integers(1, 10)
    elif mode == "big":
        val = st.integers(1, 10**9)
    else:
        val = st.one_of(
            st.integers(1, 10),
            st.integers(10**9 - 10, 10**9),
            st.integers(1, 10**9),
        )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n" + "".join(f"{x}\n" for x in a)


def inputs():
    return _gen()
