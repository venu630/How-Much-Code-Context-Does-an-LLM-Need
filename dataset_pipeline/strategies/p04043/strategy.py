# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 5 7\n",
    "7 7 5\n",
    "5 7 5\n",
    "7 5 5\n",
    "1 1 1\n",
    "10 10 10\n",
    "1 2 3\n",
    "5 7 7\n",
    "10 3 10\n",
    "4 6 6\n",
]


@st.composite
def _structured(draw):
    v = st.integers(min_value=1, max_value=10)
    kind = draw(st.sampled_from(["perm", "ab", "bc", "ca", "all", "rand"]))
    if kind == "perm":
        a, b, c = draw(st.permutations([5, 5, 7]))
    elif kind == "ab":
        x = draw(st.sampled_from([5, 7]) | v)
        a, b, c = x, x, draw(st.sampled_from([5, 7]) | v)
    elif kind == "bc":
        x = draw(st.sampled_from([5, 7]) | v)
        a, b, c = draw(st.sampled_from([5, 7]) | v), x, x
    elif kind == "ca":
        x = draw(st.sampled_from([5, 7]) | v)
        a, b, c = x, draw(st.sampled_from([5, 7]) | v), x
    elif kind == "all":
        x = draw(v)
        a, b, c = x, x, x
    else:
        a, b, c = draw(v), draw(v), draw(v)
    return f"{a} {b} {c}\n"


def inputs():
    return _structured()
