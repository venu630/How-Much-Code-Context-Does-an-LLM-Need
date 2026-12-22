import string
from hypothesis import strategies as st

EXAMPLES = [
    "abcbcba\n",
    "mississippi\n",
    "ababacaca\n",
    "aaaaa\n",
    "a\n",
    "z\n",
    "abababababababababab\n",
    "abcabcabcabcabcabcabcabcabcabc\n",
    "zyxwvutsrqponmlkjihgfedcba\n",
    "a" * 200 + "\n",
    "bababbababbabbababbababbabbababbab\n",
]


def _fib_word(k):
    a, b = "b", "ba"
    for _ in range(k):
        a, b = b, b + a
    return b


@st.composite
def _repeated(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "ba", "xyz", "cab", string.ascii_lowercase[:5]]))
    pat = draw(st.text(alphabet=alpha, min_size=1, max_size=8))
    reps = draw(st.integers(1, max(1, 200 // len(pat))))
    s = pat * reps
    # optional mutations
    nm = draw(st.integers(0, 3))
    s = list(s)
    for _ in range(nm):
        i = draw(st.integers(0, len(s) - 1))
        s[i] = draw(st.sampled_from(alpha))
    s = "".join(s)[:200]
    return s + "\n"


@st.composite
def _small_alpha(draw):
    k = draw(st.integers(1, 4))
    alpha = draw(st.sampled_from([string.ascii_lowercase[i:i + k] for i in range(0, 26 - k + 1, 3)]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=200))
    return s + "\n"


@st.composite
def _general(draw):
    s = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=200))
    return s + "\n"


@st.composite
def _fib(draw):
    k = draw(st.integers(0, 9))
    s = _fib_word(k)[:200]
    return s + "\n"


def inputs():
    return st.one_of(
        _repeated(),
        _small_alpha(),
        _general(),
        _fib(),
        st.sampled_from(EXAMPLES),
    )
