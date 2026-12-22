import hypothesis.strategies as st

BOUNDS = [48, 51, 54, 57, 60, 64, 69, 75, 81, 91]


def fmt(x, style):
    if style == 0:
        return "%.1f" % x
    if style == 1:
        return "%.2f" % x
    if style == 2 and abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return "%.1f" % x


@st.composite
def weight(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        # Exactly on a class boundary, or just above/below it.
        b = draw(st.sampled_from(BOUNDS))
        d = draw(st.sampled_from([0, 0.01, -0.01, 0.1, -0.1]))
        x = b + d
    elif kind == 1:
        # Biased towards the region of interest (weights above 54).
        x = draw(st.integers(5401, 15000)) / 100.0
    elif kind == 2:
        x = draw(st.integers(400, 1500)) / 10.0
    else:
        x = float(draw(st.integers(40, 150)))
    x = min(max(x, 40.0), 150.0)
    style = draw(st.integers(0, 2))
    return fmt(x, style)


@st.composite
def gen(draw):
    ws = draw(st.lists(weight(), min_size=1, max_size=50))
    return "\n".join(ws) + "\n"


def inputs():
    return gen()


EXAMPLES = [
    "60.2\n70.2\n48.0\n80.2\n",
    "40\n",
    "150\n",
    "48.00\n51.00\n54.00\n57.00\n60.00\n64.00\n69.00\n75.00\n81.00\n91.00\n",
    "48.01\n51.01\n54.01\n57.01\n60.01\n64.01\n69.01\n75.01\n81.01\n91.01\n",
    "55.5\n58.0\n62.3\n66.6\n72.0\n78.9\n85.0\n100.0\n150.0\n",
    "91.0\n91.1\n90.9\n",
    "54.0\n54.1\n",
]
