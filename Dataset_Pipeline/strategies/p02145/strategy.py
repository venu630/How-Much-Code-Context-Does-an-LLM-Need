# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

L = string.ascii_lowercase


def _enc(k):
    s = ""
    k += 1
    while k > 0:
        k -= 1
        s = L[k % 26] + s
        k //= 26
    return s


def _build(pairs, singles):
    out = []
    used_single = set()
    for idx, ((a, b), sg) in enumerate(zip(pairs, singles)):
        if a == b and sg and a not in used_single:
            used_single.add(a)
            out.append(a)
        else:
            out.append(a + _enc(idx) + b)
    return str(len(out)) + "\n" + "\n".join(out) + "\n"


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=26))
    alpha = draw(st.lists(st.sampled_from(L), min_size=k, max_size=k, unique=True))
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 40), st.integers(1, 200)))
    ch = st.sampled_from(alpha)
    pairs = draw(st.lists(st.tuples(ch, ch), min_size=n, max_size=n))
    singles = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    return _build(pairs, singles)


def inputs():
    return _gen()


EXAMPLES = [
    "5\nyou\nate\nmy\nhum\ntoast\n",
    "7\nshe\nsells\nsea\nshells\nby\nthe\nseashore\n",
    "1\na\n",
    "1\nzyx\n",
    "3\naba\nab\nba\n",
    "4\nab\nbc\nca\naa\n",
    "26\n" + "\n".join(L[i] + L[(i + 1) % 26] for i in range(26)) + "\n",
    "3\n" + "a" * 99 + "\n" + "b" * 99 + "\nab\n",
    "200\n" + "\n".join("a" + _enc(i) + "b" if i % 2 == 0 else "b" + _enc(i) + "a" for i in range(200)) + "\n",
]
