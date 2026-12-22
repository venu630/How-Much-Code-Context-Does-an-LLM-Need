import string
from hypothesis import strategies as st

EXAMPLES = [
    "serval\n",
    "jackal\n",
    "zzz\n",
    "whbrjpjyhsrywlqjxdbrbaomnw\n",
    "a\n",
    "ab\n",
    "a" + "b" * 99 + "\n",
    (string.ascii_lowercase * 4)[:100] + "\n",
    "z" * 100 + "\n",
    "b" * 50 + "a" + "b" * 49 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    n = draw(st.integers(1, 100))
    if mode == 0:
        k = draw(st.integers(1, 4))
        alpha = string.ascii_lowercase[:k]
        s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    elif mode == 1:
        s = draw(st.text(alphabet=string.ascii_lowercase, min_size=n, max_size=n))
    elif mode == 2:
        c = draw(st.sampled_from(string.ascii_lowercase))
        period = draw(st.integers(1, 30))
        filler = draw(st.text(alphabet=string.ascii_lowercase, min_size=n, max_size=n))
        s = "".join(c if i % period == 0 else filler[i] for i in range(n))
    else:
        small = st.integers(1, 3)
        s = draw(st.sampled_from(["a", "zz", "ab", "ba", "abc", "aba", "zyx"]))
        if draw(small) == 1:
            s = s * draw(st.integers(1, 30))
            s = s[:100]
    return s + "\n"


def inputs():
    return _gen()
