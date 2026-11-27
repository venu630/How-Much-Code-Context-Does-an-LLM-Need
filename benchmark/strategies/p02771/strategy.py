# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 3\n3 3 -4 -2\n",
    "2 1\n1 1\n",
    "2 1\n-5 3\n",
    "10 40\n5 4 3 2 -1 0 0 0 0 0\n",
    "3 3\n-1000000000 1000000000 -1000000000\n",
    "5 1\n1 2 3 4 5\n",
    "5 10\n-1 -2 -3 -4 -5\n",
    "6 7\n-3 0 0 2 7 -1\n",
    "3 2\n1000000000 1000000000 1000000000\n",
]


@st.composite
def _pairs(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    big = draw(st.booleans())
    lim = 10**9 if big else 10
    vals = draw(st.lists(st.integers(min_value=-lim, max_value=lim), min_size=n, max_size=n))
    if 0 in vals and not any(v < 0 for v in vals):
        # ensure a negative exists so the program doesn't hit an unbound variable
        idx = draw(st.integers(min_value=0, max_value=n - 1))
        vals[idx] = -draw(st.integers(min_value=1, max_value=lim))
    total = n * (n - 1) // 2
    k = draw(st.one_of(
        st.just(1),
        st.just(total),
        st.integers(min_value=1, max_value=total),
    ))
    return "%d %d\n%s\n" % (n, k, " ".join(map(str, vals)))


def inputs():
    return _pairs()
