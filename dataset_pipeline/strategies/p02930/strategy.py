# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "2\n",
    "4\n",
    "5\n",
    "8\n",
    "17\n",
    "256\n",
    "257\n",
    "500\n",
]


def inputs():
    small = st.integers(min_value=2, max_value=20)
    powers = st.sampled_from([2, 4, 8, 16, 32, 64, 128, 256])
    near_pow = st.builds(
        lambda p, d: min(500, max(2, p + d)),
        st.sampled_from([2, 4, 8, 16, 32, 64, 128, 256]),
        st.sampled_from([-1, 0, 1]),
    )
    anyn = st.integers(min_value=2, max_value=500)
    return st.one_of(small, powers, near_pow, anyn).map(lambda n: f"{n}\n")
