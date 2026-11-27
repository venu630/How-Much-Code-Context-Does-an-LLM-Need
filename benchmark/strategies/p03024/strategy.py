# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "oxoxoxoxoxoxox\n",
    "xxxxxxxx\n",
    "o\n",
    "x\n",
    "ooooooooooooooo\n",
    "xxxxxxxxxxxxxxx\n",
    "xxxxxxxoooooooo\n",
    "xxxxxxxxooooooo\n",
    "xxxxxxx\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=15))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        s = draw(st.lists(st.sampled_from("ox"), min_size=k, max_size=k))
        return "".join(s) + "\n"
    # near the 7/8 boundary of losses
    target = draw(st.integers(min_value=max(0, min(k, 6)), max_value=min(k, 9)))
    positions = draw(st.permutations(list(range(k))))
    xs = set(positions[:target])
    s = "".join("x" if i in xs else "o" for i in range(k))
    return s + "\n"


def inputs():
    return _gen()
