# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "41 2\n5 6\n",
    "10 2\n5 6\n",
    "11 2\n5 6\n",
    "314 15\n9 26 5 35 8 9 79 3 23 8 46 2 6 43 3\n",
    "1 1\n1\n",
    "1 1\n2\n",
    "1000000 1\n10000\n",
    "1000000 5\n10000 10000 10000 10000 10000\n",
    "50000 5\n10000 10000 10000 10000 10000\n",
    "49999 5\n10000 10000 10000 10000 10000\n",
]


@st.composite
def _gen(draw):
    m = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    hi = 10 if small else 10000
    a = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=m, max_size=m))
    s = sum(a)
    mode = draw(st.sampled_from(["any", "eq", "less", "more"]))
    if mode == "any":
        n = draw(st.integers(min_value=1, max_value=10**6))
    elif mode == "eq":
        n = s
    elif mode == "less":
        n = draw(st.integers(min_value=max(1, s - 100), max_value=max(1, s - 1)))
    else:
        n = draw(st.integers(min_value=s, max_value=min(10**6, s + 1000)))
    n = max(1, min(10**6, n))
    return f"{n} {m}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
