from hypothesis import strategies as st

EXAMPLES = [
    "PD?D??P\n",
    "P?P?\n",
    "?\n",
    "?D\n",
    "?P\n",
    "??\n",
    "???????\n",
    "?PD?DP??D?\n",
    "D\n",
    "?" * 200 + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        alpha = st.sampled_from("PD?")
    elif mode == 1:
        alpha = st.sampled_from("??PD")
    elif mode == 2:
        alpha = st.just("?")
    else:
        alpha = st.sampled_from("PD")
    chars = draw(st.lists(alpha, min_size=n, max_size=n))
    if draw(st.integers(min_value=0, max_value=4)) != 0:
        chars[0] = "?"
    return "".join(chars) + "\n"


def inputs():
    return _gen()
