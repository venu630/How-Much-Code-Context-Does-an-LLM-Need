# MASK_UNREACHABLE
from hypothesis import strategies as st
import string
import itertools

_letters = string.ascii_lowercase


def _distinct_200():
    out = []
    for a in _letters:
        for b in _letters:
            out.append(a + b)
            if len(out) == 200:
                return out
    return out


EXAMPLES = [
    "3\napple\norange\napple\n",
    "5\ngrape\ngrape\ngrape\ngrape\ngrape\n",
    "4\naaaa\na\naaa\naa\n",
    "1\na\n",
    "1\nzzzzzzzzzz\n",
    "200\n" + "\n".join(["ab", "ba", "a", "b", "abc"] * 40) + "\n",
    "200\n" + "\n".join(_distinct_200()) + "\n",
    "6\nabcdefghij\nabcdefghij\nabcdefghi\nz\nzz\nz\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    alpha = draw(st.sampled_from(["ab", "abc", _letters]))
    maxlen = draw(st.integers(min_value=1, max_value=3 if small else 10))
    word = st.text(alphabet=alpha, min_size=1, max_size=maxlen)
    pool = draw(st.lists(word, min_size=1, max_size=max(1, min(n, 30))))
    idx = draw(st.lists(st.integers(min_value=0, max_value=len(pool) - 1),
                        min_size=n, max_size=n))
    lines = [pool[i] for i in idx]
    return str(n) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
