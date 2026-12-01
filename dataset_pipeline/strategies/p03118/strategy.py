import hypothesis.strategies as st


def _fmt(s):
    return "%d\n%s\n" % (len(s), s)


EXAMPLES = [
    "1\nX\n",
    "3\n---\n",
    "5\nX--X-\n",
    "5\nX-X-X\n",
    "20\n-X--X--X-X--X--X-X-X\n",
    "100\nX-X-X-X-X-X-X-X-X-X--X-X-X-X-X-X-X-X-X-X-X-X-X-X-X--X--X-X-X-X--X--X-X-X--X-X-X--X-X--X--X-X--X-X-X-\n",
    "2\nXX\n",
    "1\n-\n",
    "2\n-X\n",
    _fmt(("X--X-" * 40)[:200]),
]


@st.composite
def _structured(draw):
    prefix = draw(st.sampled_from(["", "-", "--"]))
    blocks = draw(st.lists(st.sampled_from(["X-", "X--"]), min_size=0, max_size=80))
    body = prefix + "".join(blocks)
    # optionally end with an X or trim trailing dashes
    tail = draw(st.sampled_from(["", "X", "trim1"]))
    if tail == "X":
        body = body + "X"
    elif tail == "trim1" and body.endswith("-"):
        body = body[:-1]
    # occasional corruption
    if body and draw(st.integers(0, 9)) == 0:
        i = draw(st.integers(0, len(body) - 1))
        c = draw(st.sampled_from("X-"))
        body = body[:i] + c + body[i + 1:]
    if not body:
        body = draw(st.sampled_from(["X", "-"]))
    body = body[:200]
    return _fmt(body)


@st.composite
def _random(draw):
    s = draw(st.text(alphabet="X-", min_size=1, max_size=200))
    return _fmt(s)


@st.composite
def _sparse_random(draw):
    n = draw(st.integers(1, 200))
    bits = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
    s = "".join("X" if b == 0 else "-" for b in bits)
    return _fmt(s)


def inputs():
    return st.one_of(_structured(), _structured(), _sparse_random(), _random())
