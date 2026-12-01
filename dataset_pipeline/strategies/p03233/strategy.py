from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 5\n4 2\n6 3\n",
    "4\n1 5\n2 6\n3 7\n4 8\n",
    "6\n19 92\n64 64\n78 48\n57 33\n73 6\n95 73\n",
    "2\n1 1\n1 1\n",
    "2\n1000000000 1000000000\n1000000000 1000000000\n",
    "2\n1 1000000000\n1000000000 1\n",
    "5\n7 7\n7 7\n7 7\n7 7\n7 7\n",
    "10\n" + "".join("%d %d\n" % (10**9 - i, i + 1) for i in range(10)),
    "30\n" + "".join("%d %d\n" % ((i * 37) % 101 + 1, (i * 53) % 97 + 1) for i in range(30)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    mode = draw(st.sampled_from(["small", "full", "extreme", "mixed"]))
    if mode == "small":
        val = st.integers(min_value=1, max_value=10)
    elif mode == "full":
        val = st.integers(min_value=1, max_value=10**9)
    elif mode == "extreme":
        val = st.sampled_from([1, 2, 10**9 - 1, 10**9])
    else:
        val = st.one_of(st.integers(min_value=1, max_value=100),
                        st.integers(min_value=1, max_value=10**9))
    lines = [str(n)]
    for _ in range(n):
        a = draw(val)
        b = draw(val)
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
