import string
import hypothesis.strategies as st

AL = string.ascii_lowercase

EXAMPLES = [
    "atcoder\n",
    "abc\n",
    "zyxwvutsrqponmlkjihgfedcba\n",
    "abcdefghijklmnopqrstuvwzyx\n",
    "a\n",
    "z\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "abcdefghijklmnopqrstuvwxy\n",
    "bacdefghijklmnopqrstuvwxyz\n",
    "azyxwvutsrqponmlkjihgfedcb\n",
]


@st.composite
def _full(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        return AL[::-1]
    perm = draw(st.permutations(list(AL)))
    if kind == 1:
        k = draw(st.integers(1, 25))
        head = perm[:26 - k]
        tail = sorted(perm[26 - k:], reverse=True)
        perm = head + tail
    return "".join(perm)


@st.composite
def _partial(draw):
    n = draw(st.integers(1, 25))
    kind = draw(st.integers(0, 2))
    if kind == 0:
        return AL[:n]
    perm = draw(st.permutations(list(AL)))
    return "".join(perm[:n])


@st.composite
def _gen(draw):
    if draw(st.booleans()):
        s = draw(_full())
    else:
        s = draw(_partial())
    return s + "\n"


def inputs():
    return _gen()
