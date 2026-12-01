# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "111\n",
    "112\n",
    "750\n",
    "100\n",
    "999\n",
    "998\n",
    "888\n",
    "889\n",
    "110\n",
]


def inputs():
    rep = [111 * d for d in range(1, 10)]
    special = st.sampled_from(rep).flatmap(
        lambda r: st.sampled_from([max(100, r - 1), r, min(999, r + 1)])
    )
    n = st.one_of(st.integers(min_value=100, max_value=999), special,
                  st.sampled_from([100, 999]))
    return n.map(lambda x: f"{x}\n")
