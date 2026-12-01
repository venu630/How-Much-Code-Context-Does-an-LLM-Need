# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10\n",
    "1\n",
    "999\n",
    "1000\n",
    "2\n",
    "4\n",
    "3\n",
    "961\n",
    "512\n",
    "128\n",
]

_POWERS = sorted({b ** p for b in range(1, 32) for p in range(2, 11) if b ** p <= 1000})


def inputs():
    near = st.sampled_from(_POWERS).flatmap(
        lambda v: st.sampled_from([max(1, v - 1), v, min(1000, v + 1)])
    )
    x = st.one_of(
        st.integers(min_value=1, max_value=1000),
        near,
        st.sampled_from([1, 2, 3, 1000, 999]),
    )
    return x.map(lambda v: f"{v}\n")
