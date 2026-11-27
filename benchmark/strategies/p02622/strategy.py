# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "cupofcoffee\ncupofhottea\n",
    "abcde\nbcdea\n",
    "apple\napple\n",
    "a\na\n",
    "a\nb\n",
    "a" * 200 + "\n" + "b" * 200 + "\n",
    "z" * 200 + "\n" + "z" * 200 + "\n",
    ("ab" * 100) + "\n" + ("ba" * 100) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 3:
        alpha = "ab"
    else:
        alpha = string.ascii_lowercase
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    if mode == 0:
        t = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    elif mode == 1:
        t = list(s)
        k = draw(st.integers(min_value=0, max_value=n))
        idxs = draw(st.lists(st.integers(min_value=0, max_value=n - 1), max_size=k))
        for i in idxs:
            t[i] = draw(st.sampled_from(alpha))
        t = "".join(t)
    elif mode == 2:
        t = s
    else:
        t = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return s + "\n" + t + "\n"


def inputs():
    return _gen()
