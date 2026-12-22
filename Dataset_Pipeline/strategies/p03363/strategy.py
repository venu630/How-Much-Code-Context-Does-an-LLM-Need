# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n1 3 -4 2 2 -2\n",
    "7\n1 -1 1 -1 1 -1 1\n",
    "5\n1 -2 3 -4 5\n",
    "1\n0\n",
    "1\n1000000000\n",
    "2\n1000000000 -1000000000\n",
    "10\n0 0 0 0 0 0 0 0 0 0\n",
    "200\n" + " ".join(["1000000000", "-1000000000"] * 100) + "\n",
    "4\n-1000000000 -1000000000 -1000000000 -1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["full", "small", "pairs"]))
    if mode == "full":
        a = draw(st.lists(st.integers(-10**9, 10**9), min_size=n, max_size=n))
    elif mode == "small":
        k = draw(st.integers(0, 5))
        a = draw(st.lists(st.integers(-k, k), min_size=n, max_size=n))
    else:
        a = []
        while len(a) < n:
            x = draw(st.integers(-10**9, 10**9))
            if len(a) + 2 <= n and draw(st.booleans()):
                a += [x, -x]
            else:
                a.append(x)
    return str(n) + "\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
