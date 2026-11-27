# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "3\nabc\ncde\n",
    "1\na\nz\n",
    "4\nexpr\nexpr\n",
    "1\na\na\n",
    "100\n" + "a" * 100 + "\n" + "a" * 100 + "\n",
    "100\n" + "a" * 100 + "\n" + "b" * 100 + "\n",
    "100\n" + "ab" * 50 + "\n" + "ba" * 50 + "\n",
    "5\naabaa\nbaaab\n",
    "2\nab\nba\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    letters = st.text(alphabet=alpha, min_size=n, max_size=n)
    s = draw(letters)
    if mode == 0:
        t = draw(letters)
    elif mode == 1:
        t = s
    else:
        k = draw(st.integers(min_value=0, max_value=n))
        rest = draw(st.text(alphabet=alpha, min_size=k, max_size=k))
        t = s[k:] + rest
    return "%d\n%s\n%s\n" % (n, s, t)


def inputs():
    return _gen()
