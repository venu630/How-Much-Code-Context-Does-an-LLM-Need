# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n<><\n",
    "5\n<<<<\n",
    "20\n>>>><>>><>><>>><<>>\n",
    "2\n<\n",
    "2\n>\n",
    "3\n><\n",
    "60\n" + "<>" * 29 + ">" + "\n",
    "80\n" + ">" * 79 + "\n",
    "70\n" + "<<>" * 23 + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 80)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from("<>"), min_size=n - 1, max_size=n - 1)))
    elif mode == 1:
        c = draw(st.sampled_from("<>"))
        s = c * (n - 1)
    elif mode == 2:
        s = "".join("<>"[i % 2] for i in range(n - 1))
    else:
        pat = draw(st.text(alphabet="<>", min_size=1, max_size=4))
        s = (pat * n)[: n - 1]
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
