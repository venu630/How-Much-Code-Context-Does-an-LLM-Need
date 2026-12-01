from hypothesis import strategies as st
import string

LET = string.ascii_lowercase


def _fmt(s):
    return f"{len(s)}\n{s}\n"


EXAMPLES = [
    _fmt("ababa"),
    _fmt("xy"),
    _fmt("strangeorange"),
    _fmt("aa"),
    _fmt("a" * 200),
    _fmt("ab" * 100),
    _fmt(LET * 7 + "abcdefghijklmnopqr"),
    _fmt("abcabcabdabcabcabd" * 11),
    _fmt("zyxwvutsrqponmlkjihgfedcba"),
]


@st.composite
def _random_str(draw):
    k = draw(st.integers(1, 26))
    alpha = LET[:k] if draw(st.booleans()) else "".join(
        draw(st.lists(st.sampled_from(LET), min_size=1, max_size=k, unique=True)))
    n = draw(st.integers(2, 200))
    return "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))


@st.composite
def _periodic(draw):
    p = draw(st.text(alphabet=LET[:draw(st.integers(1, 5))], min_size=1, max_size=10))
    n = draw(st.integers(2, 200))
    s = (p * (n // len(p) + 1))[:n]
    # maybe mutate a few positions
    s = list(s)
    m = draw(st.integers(0, 3))
    for _ in range(m):
        i = draw(st.integers(0, n - 1))
        s[i] = draw(st.sampled_from(LET[:4]))
    return "".join(s)


@st.composite
def _blocks(draw):
    blocks = draw(st.lists(st.text(alphabet="abc", min_size=1, max_size=12), min_size=1, max_size=4))
    parts = draw(st.lists(st.sampled_from(blocks), min_size=2, max_size=20))
    s = "".join(parts)[:200]
    if len(s) < 2:
        s = s + "ab"
    return s


@st.composite
def _single(draw):
    c = draw(st.sampled_from(LET))
    n = draw(st.integers(2, 200))
    return c * n


def inputs():
    return st.one_of(_random_str(), _periodic(), _blocks(), _single()).map(_fmt)
