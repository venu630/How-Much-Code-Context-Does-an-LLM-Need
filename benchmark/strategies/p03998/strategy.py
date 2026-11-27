import string
from hypothesis import strategies as st

EXAMPLES = [
    "aca\naccc\nca\n",
    "abcb\naacb\nbccc\n",
    "a\nb\nc\n",
    "a\na\na\n",
    "b\nc\na\n",
    "c\nc\nc\n",
    "a" * 100 + "\n" + "b" * 100 + "\n" + "c" * 100 + "\n",
    ("abc" * 34)[:100] + "\n" + ("cba" * 34)[:100] + "\n" + ("bca" * 34)[:100] + "\n",
    "bbbbbbbbbbb\nccccccccccca\naaaaab\n",
]


def _deck():
    return st.one_of(
        st.text(alphabet="abc", min_size=1, max_size=5),
        st.text(alphabet="abc", min_size=1, max_size=100),
        st.builds(lambda ch, n: ch * n, st.sampled_from("abc"), st.integers(1, 100)),
    )


@st.composite
def _gen(draw):
    a = draw(_deck())
    b = draw(_deck())
    c = draw(_deck())
    return a + "\n" + b + "\n" + c + "\n"


def inputs():
    return _gen()
