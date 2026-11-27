# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

def _fmt(rows):
    return str(len(rows)) + "\n" + "".join(f"{s} {p}\n" for s, p in rows)

EXAMPLES = [
    "6\nkhabarovsk 20\nmoscow 10\nkazan 50\nkazan 35\nmoscow 60\nkhabarovsk 40\n",
    "10\n" + "".join(f"yakutsk {10*i}\n" for i in range(1, 11)),
    "1\na 0\n",
    "3\naa 5\na 100\nab 0\n",
    _fmt([(("abcdefghij", "z", "a", "zz")[i % 4], i) for i in range(100)]),
    "2\nzzzzzzzzzz 0\naaaaaaaaaa 100\n",
    "4\nb 1\nba 2\nb 3\na 4\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    scores = draw(st.permutations(list(range(101))))[:n]
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    name = st.text(alphabet=alpha, min_size=1, max_size=10)
    pool = draw(st.lists(name, min_size=1, max_size=min(n, 8)))
    rows = []
    for i in range(n):
        s = draw(st.sampled_from(pool))
        rows.append((s, scores[i]))
    return _fmt(rows)

def inputs():
    return _gen()
