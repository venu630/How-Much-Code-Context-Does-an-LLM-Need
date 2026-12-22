# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "9 3\n8 3\n4 2\n2 1\n",
    "100 6\n1 1\n2 3\n3 9\n4 27\n5 81\n6 243\n",
    "9999 10\n540 7550\n691 9680\n700 9790\n510 7150\n415 5818\n551 7712\n587 8227\n619 8671\n588 8228\n176 2461\n",
    "1 1\n1 1\n",
    "1 1\n10000 10000\n",
    "10000 1\n1 10000\n",
    "10000 2\n10000 10000\n1 1\n",
    "5 3\n2 5\n2 5\n2 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    # keep n*h moderate so the O(n*h) DP stays fast
    max_h = min(10000, max(1, 200000 // n))
    h = draw(st.one_of(
        st.integers(min_value=1, max_value=min(20, max_h)),
        st.integers(min_value=1, max_value=max_h),
        st.just(max_h),
    ))
    a_strat = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10000),
        st.integers(min_value=max(1, h - 2), max_value=min(10000, h + 2)),
    )
    b_strat = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10000),
        st.sampled_from([1, 10000]),
    )
    rows = [(draw(a_strat), draw(b_strat)) for _ in range(n)]
    lines = [f"{h} {n}"] + [f"{a} {b}" for a, b in rows]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
