# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 4 3\n3 2 3\n",
    "2\n2 1\n1 2\n",
    "4\n1 2 3 4\n5 6 7 8\n",
    "5\n28 15 22 43 31\n20 22 43 33 32\n",
    "5\n4 46 6 38 43\n33 15 18 27 37\n",
    "1\n50\n1\n",
    "12\n" + " ".join(["1"] * 12) + "\n" + " ".join(["1"] * 12) + "\n",
    "12\n" + " ".join(str(50 - i) for i in range(12)) + "\n" + " ".join(str(i + 1) for i in range(12)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 13), st.sampled_from([1, 2, 12])))
    hi = draw(st.sampled_from([3, 5, 10, 50]))
    v = st.integers(1, hi)
    a = draw(st.lists(v, min_size=n, max_size=n))
    b = draw(st.lists(v, min_size=n, max_size=n))
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


def inputs():
    return _gen()
