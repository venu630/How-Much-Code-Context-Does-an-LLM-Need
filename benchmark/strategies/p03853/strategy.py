# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n*.\n.*\n",
    "1 4\n***.\n",
    "9 20\n.....***....***.....\n....*...*..*...*....\n...*.....**.....*...\n...*.....*......*...\n....*.....*....*....\n.....**..*...**.....\n.......*..*.*.......\n........**.*........\n.........**.........\n",
    "1 1\n.\n",
    "1 1\n*\n",
    "100 100\n" + ("*" * 100 + "\n") * 100,
    "100 1\n" + ".\n" * 100,
    "1 100\n" + ".*" * 50 + "\n",
    "3 5\n.....\n*****\n.*.*.\n",
]


@st.composite
def _gen(draw):
    h = draw(st.integers(1, 100))
    w = draw(st.integers(1, 100))
    if h * w > 10000:
        w = max(1, 10000 // h)
    rows = []
    for _ in range(h):
        rows.append("".join(draw(st.lists(st.sampled_from(".*"), min_size=w, max_size=w))))
    return f"{h} {w}\n" + "\n".join(rows) + "\n"


def inputs():
    return _gen()
