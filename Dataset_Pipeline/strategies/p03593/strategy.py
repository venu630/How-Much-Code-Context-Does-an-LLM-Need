# MASK_UNREACHABLE
import string
from hypothesis import strategies as st


def _fmt(h, w, rows):
    return f"{h} {w}\n" + "\n".join(rows) + "\n"


EXAMPLES = [
    "3 4\naabb\naabb\naacc\n",
    "2 2\naa\nbb\n",
    "5 1\nt\nw\ne\ne\nt\n",
    "2 5\nabxba\nabyba\n",
    "1 1\nz\n",
    _fmt(100, 100, ["a" * 100] * 100),
    _fmt(1, 100, ["ab" * 50]),
    _fmt(3, 3, ["abc", "def", "ghi"]),
    _fmt(3, 3, ["aab", "baa", "aaa"]),
    _fmt(100, 1, [string.ascii_lowercase[i % 26] for i in range(100)]),
]


@st.composite
def _random_grid(draw):
    h = draw(st.integers(1, 40))
    w = draw(st.integers(1, 40))
    k = draw(st.integers(1, 26))
    alpha = string.ascii_lowercase[:k]
    rows = [draw(st.text(alphabet=alpha, min_size=w, max_size=w)) for _ in range(h)]
    return _fmt(h, w, rows)


@st.composite
def _palin_grid(draw):
    h = draw(st.integers(1, 30))
    w = draw(st.integers(1, 30))
    k = draw(st.integers(1, 26))
    alpha = string.ascii_lowercase[:k]
    hh = (h + 1) // 2
    hw = (w + 1) // 2
    q = [[draw(st.sampled_from(alpha)) for _ in range(hw)] for _ in range(hh)]
    g = [[None] * w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            g[i][j] = q[min(i, h - 1 - i)][min(j, w - 1 - j)]
    flat = [c for row in g for c in row]
    if draw(st.booleans()):
        flat = draw(st.permutations(flat))
    if draw(st.integers(0, 3)) == 0:
        # perturb one cell to possibly make it a No
        idx = draw(st.integers(0, len(flat) - 1))
        flat = list(flat)
        flat[idx] = draw(st.sampled_from(string.ascii_lowercase))
    rows = ["".join(flat[i * w:(i + 1) * w]) for i in range(h)]
    return _fmt(h, w, rows)


def inputs():
    return st.one_of(_random_grid(), _palin_grid(), _palin_grid())
