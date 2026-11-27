# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "sardine\n",
    "xxxx\n",
    "gone\n",
    "a\n",
    "z\n",
    "a" * 100 + "\n",
    "x" * 100 + "\n",
    string.ascii_lowercase + "\n",
    (string.ascii_lowercase * 4)[:100] + "\n",
]


def inputs():
    return st.one_of(
        st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=100),
        st.text(alphabet="x", min_size=1, max_size=100),
        st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=3),
        st.text(alphabet=string.ascii_lowercase, min_size=95, max_size=100),
    ).map(lambda s: s + "\n")
