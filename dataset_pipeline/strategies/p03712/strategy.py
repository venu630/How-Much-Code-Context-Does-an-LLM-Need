# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "2 3\nabc\narc\n",
    "1 1\nz\n",
    "1 100\n" + "a" * 100 + "\n",
    "100 1\n" + "b\n" * 100,
    "3 3\naaa\naaa\naaa\n",
    "100 100\n" + ("abcdefghijklmnopqrstuvwxyz" * 4)[:100] * 0 + "".join((string.ascii_lowercase[i % 26] * 100) + "\n" for i in range(100)),
    "2 5\nhello\nworld\n",
]


@st.composite
def _grid(draw):
    h = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    w = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "z"]))
    rows = [draw(st.text(alphabet=alpha, min_size=w, max_size=w)) for _ in range(h)]
    return f"{h} {w}\n" + "".join(r + "\n" for r in rows)


def inputs():
    return _grid()
