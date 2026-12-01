import string
from hypothesis import strategies as st

LET = string.ascii_lowercase


def _pal(chars, L):
    # chars has length >= ceil(L/2)
    h = (L + 1) // 2
    first = chars[:h]
    return first + first[: L // 2][::-1]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["strong", "strong", "strong", "pal", "pal", "rand"]))
    small_alpha = draw(st.booleans())
    alpha = LET[:2] if small_alpha else LET
    if draw(st.booleans()):
        N = draw(st.sampled_from([3, 5, 7, 9, 97, 99]))
    else:
        N = 2 * draw(st.integers(1, 49)) + 1
    m = (N - 1) // 2
    if mode == "strong":
        chars = draw(st.text(alphabet=alpha, min_size=(m + 1) // 2, max_size=(m + 1) // 2))
        A = _pal(chars, m)
        c = draw(st.sampled_from(alpha))
        S = A + c + A
    elif mode == "pal":
        chars = draw(st.text(alphabet=alpha, min_size=(N + 1) // 2, max_size=(N + 1) // 2))
        S = _pal(chars, N)
    else:
        S = draw(st.text(alphabet=alpha, min_size=N, max_size=N))
    return S + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "akasaka\n",
    "level\n",
    "atcoder\n",
    "aaa\n",
    "aba\n",
    "abc\n",
    "a" * 99 + "\n",
    "ab" * 49 + "a\n",
    ("abcba" * 10)[:49] + "z" + ("abcba" * 10)[:49] + "\n",
    "abaab" + "x" + "baaba" + "\n",
]
