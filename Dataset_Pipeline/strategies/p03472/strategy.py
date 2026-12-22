# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1 10\n3 5\n",
    "2 10\n3 5\n2 6\n",
    "4 1000000000\n1 1\n1 10000000\n1 30000000\n1 99999999\n",
    "5 500\n35 44\n28 83\n46 62\n31 79\n40 43\n",
    "1 1\n1 1\n",
    "1 1000000000\n1 1\n",
    "3 1000000000\n1000000000 1000000000\n1 1000000000\n5 7\n",
    "3 7\n2 2\n2 2\n2 2\n",
    "2 1\n1000000000 1000000000\n1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "medium", "large"]))
    if mode == "small":
        vmax = 20
    elif mode == "medium":
        vmax = 1000
    else:
        vmax = 10**9
    hmode = draw(st.sampled_from(["small", "medium", "large", "huge"]))
    hmax = {"small": 30, "medium": 5000, "large": 10**6, "huge": 10**9}[hmode]
    h = draw(st.integers(min_value=1, max_value=hmax))
    lines = [str(n) + " " + str(h)]
    for _ in range(n):
        a = draw(st.integers(min_value=1, max_value=vmax))
        b = draw(st.integers(min_value=a, max_value=vmax))
        lines.append(str(a) + " " + str(b))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
