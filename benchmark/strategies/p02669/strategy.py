# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n11 1 2 4 8\n11 1 2 2 8\n32 10 8 5 4\n29384293847243 454353412 332423423 934923490 1\n900000000000000000 332423423 454353412 934923490 987654321\n",
    "1\n1 1 1 1 1\n",
    "1\n1000000000000000000 1000000000 1000000000 1000000000 1000000000\n",
    "1\n1000000000000000000 1 1 1 1000000000\n",
    "3\n2 1000000000 1000000000 1000000000 1\n3 1 1 1 1\n5 1 1000000000 1 1\n",
    "10\n1 1 1 1 1\n2 1 1 1 1\n3 1 1 1 1\n4 1 1 1 1\n5 1 1 1 1\n6 1 1 1 1\n7 1 1 1 1\n8 1 1 1 1\n9 1 1 1 1\n10 1 1 1 1\n",
    "2\n999999999999999999 1000000000 1 1000000000 1000000000\n576460752303423488 1 1000000000 1000000000 1\n",
    "1\n1162261467 7 3 1000000000 2\n",
]


def _n_strategy():
    pows = []
    for b in (2, 3, 5):
        p = 1
        while p <= 10**18:
            pows.append(p)
            p *= b
    near = st.sampled_from(pows).flatmap(
        lambda p: st.sampled_from([max(1, p - 1), p, min(10**18, p + 1)])
    )
    return st.one_of(
        st.integers(1, 100),
        st.integers(1, 10**6),
        st.integers(1, 10**18),
        st.integers(10**17, 10**18),
        near,
        st.just(10**18),
    )


def _cost():
    return st.one_of(
        st.integers(1, 10**9),
        st.integers(1, 20),
        st.sampled_from([1, 10**9]),
    )


@st.composite
def _gen(draw):
    t = draw(st.integers(1, 10))
    lines = [str(t)]
    for _ in range(t):
        n = draw(_n_strategy())
        a, b, c, d = (draw(_cost()) for _ in range(4))
        lines.append(f"{n} {a} {b} {c} {d}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
