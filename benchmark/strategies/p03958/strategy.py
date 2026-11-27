# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7 3\n3 2 2\n",
    "6 3\n1 4 1\n",
    "100 1\n100\n",
    "1 1\n1\n",
    "2 2\n1 1\n",
    "101 2\n100 1\n",
    "200 2\n100 100\n",
    "10000 100\n" + " ".join(["100"] * 100) + "\n",
    "199 100\n" + " ".join(["100"] + ["1"] * 99) + "\n",
]


@st.composite
def _gen(draw):
    t = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        a = draw(st.lists(st.integers(min_value=1, max_value=100), min_size=t, max_size=t))
    elif mode == 1:
        big = draw(st.integers(min_value=1, max_value=100))
        rest = draw(st.lists(st.integers(min_value=1, max_value=5), min_size=t - 1, max_size=t - 1))
        a = [big] + rest
        pos = draw(st.integers(min_value=0, max_value=t - 1))
        a[0], a[pos] = a[pos], a[0]
    else:
        v = draw(st.integers(min_value=1, max_value=100))
        a = [v] * t
    return "%d %d\n%s\n" % (sum(a), t, " ".join(map(str, a)))


def inputs():
    return _gen()
