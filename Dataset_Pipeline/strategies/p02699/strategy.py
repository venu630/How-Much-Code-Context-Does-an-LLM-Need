# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n4 5\n",
    "1\n100 2\n",
    "1\n10 10\n",
    "1\n1 1\n",
    "1\n100 100\n",
    "1\n1 100\n",
    "1\n100 1\n",
    "3\n4 5\n100 2\n10 10\n",
    "2\n2 1\n1 2\n",
]


@st.composite
def _gen(draw):
    t = draw(st.integers(min_value=1, max_value=5))
    lines = [str(t)]
    for _ in range(t):
        mode = draw(st.integers(min_value=0, max_value=3))
        if mode == 0:
            s = draw(st.integers(min_value=1, max_value=100))
            w = s
        elif mode == 1:
            s = draw(st.sampled_from([1, 2, 99, 100]))
            w = draw(st.sampled_from([1, 2, 99, 100]))
        else:
            s = draw(st.integers(min_value=1, max_value=100))
            w = draw(st.integers(min_value=1, max_value=100))
        lines.append(f"{s} {w}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
