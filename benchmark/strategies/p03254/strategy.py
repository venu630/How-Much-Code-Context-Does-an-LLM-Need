# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 70\n20 30 10\n",
    "3 10\n20 30 10\n",
    "4 1111\n1 10 100 1000\n",
    "2 10\n20 20\n",
    "2 1\n1 1\n",
    "2 1000000000\n1000000000 1000000000\n",
    "5 15\n1 2 3 4 5\n",
    "5 16\n1 2 3 4 5\n",
    "100 1000000000\n" + " ".join(["1000000000"] * 100) + "\n",
    "100 1\n" + " ".join(["1"] * 100) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.sampled_from([5, 100, 10**4, 10**9]))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    else:
        hi = draw(st.sampled_from([5, 100, 10**4, 10**7]))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    s = sorted(a)
    if mode == 0:
        x = draw(st.integers(1, 10**9))
    elif mode == 1:
        k = draw(st.integers(1, n))
        x = sum(s[:k])
    elif mode == 2:
        k = draw(st.integers(1, n))
        x = sum(s[:k]) + draw(st.integers(-3, 3))
    else:
        x = sum(s) + draw(st.integers(0, 5))
    x = max(1, min(10**9, x))
    return f"{n} {x}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
