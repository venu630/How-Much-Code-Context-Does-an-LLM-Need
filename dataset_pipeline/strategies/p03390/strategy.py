# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "8\n1 4\n10 5\n3 3\n4 11\n8 9\n22 40\n8 36\n314159265 358979323\n",
    "1\n1 1\n",
    "1\n1000000000 1000000000\n",
    "3\n1 1000000000\n1000000000 1\n2 2\n",
    "4\n1 2\n2 1\n5 5\n6 7\n",
    "2\n999999999 1000000000\n31622 31623\n",
]


@st.composite
def _gen(draw):
    q = draw(st.integers(1, 100))
    val = st.one_of(
        st.integers(1, 10),
        st.integers(1, 1000),
        st.integers(1, 10**9),
        st.sampled_from([1, 2, 10**9, 10**9 - 1, 31622, 31623]),
    )
    lines = [str(q)]
    for _ in range(q):
        a = draw(val)
        if draw(st.booleans()):
            b = min(10**9, max(1, a + draw(st.integers(-2, 2))))
        else:
            b = draw(val)
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
