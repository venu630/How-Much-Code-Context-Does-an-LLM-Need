# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n8 20\n",
    "2 10\n3 5\n",
    "4 5\n10 1 2 22\n",
    "8 7\n1 7 5 6 8 2 6 5\n",
    "2 0\n1 1\n",
    "2 0\n1000000 999999\n",
    "3 1000000000\n1000000 1000000 1000000\n",
    "5 0\n7 14 21 28 35\n",
    "200 1000000000\n" + " ".join(str(1000000 - i * 37) for i in range(200)) + "\n",
    "6 3\n1 1 1 1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    small = draw(st.booleans())
    if small:
        n = draw(st.integers(min_value=2, max_value=8))
    mode = draw(st.sampled_from(["any", "small", "multiple", "large"]))
    if mode == "any":
        a = draw(st.lists(st.integers(1, 10**6), min_size=n, max_size=n))
    elif mode == "small":
        a = draw(st.lists(st.integers(1, 30), min_size=n, max_size=n))
    elif mode == "multiple":
        d = draw(st.integers(1, 1000))
        mx = max(1, 10**6 // d)
        a = [d * x for x in draw(st.lists(st.integers(1, mx), min_size=n, max_size=n))]
        # perturb a few
        idxs = draw(st.lists(st.integers(0, n - 1), max_size=3))
        for i in idxs:
            delta = draw(st.integers(-5, 5))
            a[i] = min(10**6, max(1, a[i] + delta))
    else:
        a = draw(st.lists(st.integers(900000, 10**6), min_size=n, max_size=n))
    k = draw(st.one_of(
        st.integers(0, 10),
        st.integers(0, 1000),
        st.integers(0, 10**9),
        st.just(10**9),
        st.just(0),
    ))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
