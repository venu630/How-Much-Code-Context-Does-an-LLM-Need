# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\ndxx\naxx\ncxx\n",
    "1 1\na\n",
    "1 100\n" + "z" * 100 + "\n",
    "2 1\nb\na\n",
    "4 2\naa\naa\nab\naa\n",
    "5 3\nzzz\nyyy\nxxx\nwww\nvvv\n",
    "100 1\n" + "".join(chr(ord('a') + (i * 7) % 26) + "\n" for i in range(100)),
    "100 100\n" + "".join((chr(ord('a') + i % 26) * 100) + "\n" for i in range(100)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    max_l = max(1, min(100, 15000 // n))
    l = draw(st.integers(min_value=1, max_value=max_l))
    alpha = draw(st.sampled_from(["ab", "abc", "abcdefghijklmnopqrstuvwxyz", "xyz"]))
    word = st.text(alphabet=alpha, min_size=l, max_size=l)
    strs = draw(st.lists(word, min_size=n, max_size=n))
    return f"{n} {l}\n" + "".join(s + "\n" for s in strs)


def inputs():
    return _gen()
