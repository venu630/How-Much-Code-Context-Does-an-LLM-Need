# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n3 1 4 2\n10 20 30 40\n",
    "1\n1\n10\n",
    "5\n1 2 3 4 5\n1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "9\n4 2 5 8 3 6 1 7 9\n6 8 8 4 6 3 5 7 5\n",
    "5\n5 4 3 2 1\n1 2 3 4 5\n",
    "2\n2 1\n1 1\n",
    "200\n" + " ".join(str(i) for i in range(1, 201)) + "\n" + " ".join(["1000000000"] * 200) + "\n",
    "200\n" + " ".join(str(i) for i in range(200, 0, -1)) + "\n" + " ".join(str(i) for i in range(1, 201)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    mode = draw(st.sampled_from(["perm", "inc", "dec"]))
    base = list(range(1, n + 1))
    if mode == "perm":
        h = draw(st.permutations(base))
    elif mode == "inc":
        h = base
    else:
        h = base[::-1]
    amode = draw(st.sampled_from(["small", "big", "full"]))
    if amode == "small":
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif amode == "big":
        a = draw(st.lists(st.integers(10**9 - 5, 10**9), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, h)), " ".join(map(str, a)))


def inputs():
    return _gen()
