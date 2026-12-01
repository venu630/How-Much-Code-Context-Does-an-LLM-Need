# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 70\n7 60\n1 80\n4 50\n",
    "4 3\n1 1000\n2 4\n3 1000\n4 500\n",
    "5 9\n25 8\n5 9\n4 10\n1000 1000\n6 1\n",
    "1 1\n1 1\n",
    "1 1\n1000 2\n",
    "1 1000\n1000 1000\n",
    "2 5\n3 5\n3 6\n",
    "100 500\n" + "".join(f"{1000 - i} {i * 10 + 1}\n" for i in range(100)),
    "100 1\n" + "".join(f"{i + 1} {2 + i}\n" for i in range(100)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    small = draw(st.booleans())
    hi = draw(st.integers(1, 20)) if small else 1000
    T = draw(st.integers(1, 1000)) if not small else draw(st.integers(1, min(1000, hi + 2)))
    hi_c = max(hi, 1)
    hi_t = max(hi, 1)
    maxpairs = hi_c * hi_t
    n = min(n, maxpairs)
    pairs = draw(st.lists(
        st.tuples(st.integers(1, hi_c), st.integers(1, hi_t)),
        min_size=n, max_size=n, unique=True))
    lines = [f"{len(pairs)} {T}"] + [f"{c} {t}" for c, t in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
