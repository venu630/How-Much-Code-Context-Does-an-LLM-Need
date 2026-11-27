# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "2 3\nrrr\nbrg\n",
    "6 3\nxya\nxya\nayz\nayz\nxaz\nxaz\n",
    "4 2\nay\nxa\nxy\nay\n",
    "5 5\naaaaa\nabbba\nababa\nabbba\naaaaa\n",
    "7 10\nxxxxxxxxxx\nccccxxffff\ncxxcxxfxxx\ncxxxxxffff\ncxxcxxfxxx\nccccxxfxxx\nxxxxxxxxxx\n",
    "1 2\naa\n",
    "1 2\nab\n",
    "3 2\naa\naa\naa\n",
    "40 40\n" + "".join(("ab" * 20) + "\n" for _ in range(40)),
]


@st.composite
def _grid(draw):
    H = draw(st.integers(min_value=1, max_value=40))
    W = draw(st.integers(min_value=2, max_value=40))
    k = draw(st.sampled_from([1, 2, 3, 5, 26]))
    alpha = draw(st.sampled_from([string.ascii_lowercase[:k], string.ascii_lowercase[26 - k:]]))
    rows = []
    for _ in range(H):
        row = draw(st.text(alphabet=alpha, min_size=W, max_size=W))
        rows.append(row)
    return "%d %d\n" % (H, W) + "".join(r + "\n" for r in rows)


def inputs():
    return _grid()
