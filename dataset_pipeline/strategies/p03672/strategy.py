# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "abaababaab\n",
    "xxxx\n",
    "abcabcabcabc\n",
    "akasakaakasakasakaakas\n",
    "a" * 200 + "\n",
    "aaaa\n",
    ("xyz" * 20 + "q" * 40) * 2 + "\n",
    ("ab" * 2 + "c") * 2 + "\n",
    ("z" * 49 + "y" * 2) * 2 + "\n",
]


@st.composite
def _gen(draw):
    alpha = draw(st.sampled_from(["ab", "a", "abc", string.ascii_lowercase]))
    ulen = draw(st.integers(min_value=1, max_value=50))
    max_v = 100 - 2 * ulen
    vlen = draw(st.integers(min_value=0, max_value=max_v))
    U = draw(st.text(alphabet=alpha, min_size=ulen, max_size=ulen))
    V = draw(st.text(alphabet=alpha, min_size=vlen, max_size=vlen))
    T = U + U + V
    S = T + T
    return S + "\n"


def inputs():
    return _gen()
