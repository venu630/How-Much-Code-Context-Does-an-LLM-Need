# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "4\ncabaacba\n",
    "1\naa\n",
    "1\nab\n",
    "4\nabcdefgh\n",
    "11\nmippiisssisssiipsspiim\n",
    "12\naaaaaaaaaaaaaaaaaaaaaaaa\n",
    "2\nabba\n",
    "10\nabababababbabababababa\n"[:3] + "abababababbabababababa"[:20] + "\n",
    "13\nzyxwvutsrqponmlkjihgfedcba\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    k = draw(st.sampled_from([1, 2, 2, 3, 26]))
    alpha = string.ascii_lowercase[:k]
    mode = draw(st.sampled_from(["random", "pal", "random"]))
    if mode == "pal":
        # first half random, second half a reversed permutation-ish copy, often gives nonzero
        half = draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n))
        s = "".join(half) + "".join(reversed(half))
    else:
        s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=2 * n, max_size=2 * n)))
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
