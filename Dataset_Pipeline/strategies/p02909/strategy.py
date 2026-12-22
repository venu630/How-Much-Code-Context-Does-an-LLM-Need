from hypothesis import strategies as st
import string

EXAMPLES = [
    "5\nababa\n",
    "2\naa\n",
    "2\nab\n",
    "1\na\n",
    "13\nstrangeorange\n",
    "6\naaaaaa\n",
    "8\nabcdabcd\n",
    "200\n" + ("ab" * 100) + "\n",
    "150\n" + ("abc" * 50) + "\n",
    "26\n" + string.ascii_lowercase + "\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(min_value=0, max_value=9))
    if kind == 0:
        n = draw(st.integers(min_value=1, max_value=3))
    elif kind <= 6:
        n = draw(st.integers(min_value=2, max_value=40))
    else:
        n = draw(st.integers(min_value=2, max_value=200))
    alpha_size = draw(st.sampled_from([1, 2, 2, 3, 4, 26]))
    alphabet = string.ascii_lowercase[:alpha_size]
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from(alphabet), min_size=n, max_size=n)))
    elif mode == 1:
        plen = draw(st.integers(min_value=1, max_value=max(1, min(n, 10))))
        pat = "".join(draw(st.lists(st.sampled_from(alphabet), min_size=plen, max_size=plen)))
        s = (pat * (n // plen + 1))[:n]
    else:
        half = draw(st.integers(min_value=0, max_value=n // 2))
        rep = "".join(draw(st.lists(st.sampled_from(alphabet), min_size=half, max_size=half)))
        rest = n - 2 * half
        mid = "".join(draw(st.lists(st.sampled_from(alphabet), min_size=rest, max_size=rest)))
        s = rep + mid + rep
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
