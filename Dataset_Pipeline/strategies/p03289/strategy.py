# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "AtCoder\n",
    "ACoder\n",
    "AcycliC\n",
    "AtCoCo\n",
    "Atcoder\n",
    "AbCd\n",
    "AbcdefghCj\n",
    "AxyzAbCdef\n",
    "aaCa\n",
    "ABCDEFGHIJ\n",
]

letters = string.ascii_letters
lower = string.ascii_lowercase


@st.composite
def _near_ac(draw):
    n = draw(st.integers(4, 10))
    chars = [draw(st.sampled_from(lower)) for _ in range(n)]
    chars[0] = "A"
    pos = draw(st.integers(2, n - 2))
    chars[pos] = "C"
    mode = draw(st.integers(0, 5))
    if mode == 1:
        chars[0] = draw(st.sampled_from(letters))
    elif mode == 2:
        i = draw(st.integers(1, n - 1))
        chars[i] = draw(st.sampled_from("AC"))
    elif mode == 3:
        i = draw(st.integers(1, n - 1))
        chars[i] = draw(st.sampled_from(string.ascii_uppercase))
    elif mode == 4:
        chars[pos] = draw(st.sampled_from(lower))
        i = draw(st.sampled_from([1, n - 1]))
        chars[i] = "C"
    return "".join(chars) + "\n"


@st.composite
def _random(draw):
    n = draw(st.integers(4, 10))
    s = "".join(draw(st.sampled_from(letters)) for _ in range(n))
    return s + "\n"


def inputs():
    return st.one_of(_near_ac(), _random())
