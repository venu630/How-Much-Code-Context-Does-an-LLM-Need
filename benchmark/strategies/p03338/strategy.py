# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "6\naabbca\n",
    "10\naaaaaaaaaa\n",
    "45\ntgxgdqkyjzhyputjjtllptdfxocrylqfqjynmfbfucbir\n",
    "2\nab\n",
    "2\naa\n",
    "100\n" + (string.ascii_lowercase * 4)[:100] + "\n",
    "100\n" + "z" * 100 + "\n",
    "26\n" + string.ascii_lowercase + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 100), st.just(100)))
    alpha = draw(st.sampled_from(["ab", "abc", "abcde", string.ascii_lowercase]))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
