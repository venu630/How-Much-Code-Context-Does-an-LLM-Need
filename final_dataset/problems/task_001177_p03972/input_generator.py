from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n3\n5\n2\n7\n",
    "4 3\n2\n4\n8\n1\n2\n9\n3\n",
    "1 1\n1\n1\n",
    "1 1\n100000000\n100000000\n",
    "1 5\n7\n1\n2\n3\n4\n5\n",
    "5 1\n5\n4\n3\n2\n1\n9\n",
    "6 6\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n",
    "8 7\n100000000\n1\n50\n3\n99999999\n2\n2\n7\n6\n5\n4\n3\n2\n1\n100000000\n",
]


@st.composite
def _gen(draw):
    W = draw(st.integers(min_value=1, max_value=100))
    H = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.sampled_from(["small", "full", "mixed"]))
    if mode == "small":
        val = st.integers(min_value=1, max_value=5)
    elif mode == "full":
        val = st.integers(min_value=1, max_value=10**8)
    else:
        val = st.one_of(st.integers(min_value=1, max_value=10),
                        st.integers(min_value=1, max_value=10**8),
                        st.just(10**8))
    p = draw(st.lists(val, min_size=W, max_size=W))
    q = draw(st.lists(val, min_size=H, max_size=H))
    lines = [f"{W} {H}"] + [str(x) for x in p] + [str(x) for x in q]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
