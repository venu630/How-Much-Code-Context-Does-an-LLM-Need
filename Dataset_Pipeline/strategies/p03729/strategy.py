# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "rng gorilla apple\n",
    "yakiniku unagi sushi\n",
    "a a a\n",
    "aaaaaaaaab aaaaaaaaaa aaaaaaaaab\n",
    "zzzzzzzzzz zzzzzzzzzz zzzzzzzzzz\n",
    "ab ba ab\n",
    "ab bc dz\n",
    "x y z\n",
]

def _word(alpha):
    return st.text(alphabet=alpha, min_size=1, max_size=10)

@st.composite
def _chain(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a = draw(_word(string.ascii_lowercase))
        bmid = draw(st.text(alphabet=string.ascii_lowercase, min_size=0, max_size=9))
        b = a[-1] + bmid
        c = b[-1] + draw(st.text(alphabet=string.ascii_lowercase, min_size=0, max_size=9))
        return f"{a} {b} {c}\n"
    elif mode == 1:
        alpha = "ab"
        a = draw(_word(alpha)); b = draw(_word(alpha)); c = draw(_word(alpha))
        return f"{a} {b} {c}\n"
    else:
        alpha = string.ascii_lowercase
        a = draw(_word(alpha)); b = draw(_word(alpha)); c = draw(_word(alpha))
        return f"{a} {b} {c}\n"

def inputs():
    return _chain()
