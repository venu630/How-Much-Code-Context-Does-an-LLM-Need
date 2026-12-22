# MASK_UNREACHABLE
import math
import hypothesis.strategies as st

EXAMPLES = [
    "0.0,0.0\n0.0,1.0\n1.0,1.0\n2.0,0.0\n1.0,-1.0\n",
    "0.0,0.0\n1.0,0.0\n0.0,1.0\n",
    "0.0,0.0\n0.0,2.0\n2.0,2.0\n2.0,0.0\n",
    "-5.5,-5.5\n5.5,-5.5\n5.5,5.5\n-5.5,5.5\n",
    "100.0,100.0\n-100.0,100.0\n-100.0,-100.0\n",
    "".join(
        "%.6f,%.6f\n" % (10 * math.cos(2 * math.pi * i / 20), 10 * math.sin(2 * math.pi * i / 20))
        for i in range(20)
    ),
    "".join(
        "%.6f,%.6f\n" % (3 + 7 * math.cos(2 * math.pi * i / 7), -2 + 7 * math.sin(2 * math.pi * i / 7))
        for i in range(7)
    ),
    "0,0\n3,0\n4,2\n2,4\n0,3\n",
]


@st.composite
def _poly(draw):
    n = draw(st.integers(min_value=3, max_value=20))
    angles = draw(
        st.lists(st.integers(min_value=0, max_value=359), min_size=n, max_size=n, unique=True)
    )
    angles.sort()
    if draw(st.booleans()):
        angles.reverse()
    rot = draw(st.integers(min_value=0, max_value=n - 1))
    angles = angles[rot:] + angles[:rot]
    r = draw(st.integers(min_value=1, max_value=1000))
    cx = draw(st.integers(min_value=-1000, max_value=1000))
    cy = draw(st.integers(min_value=-1000, max_value=1000))
    decimals = draw(st.sampled_from([1, 3, 6]))
    fmt = "%." + str(decimals) + "f,%." + str(decimals) + "f\n"
    lines = []
    for a in angles:
        t = math.radians(a)
        lines.append(fmt % (cx + r * math.cos(t), cy + r * math.sin(t)))
    return "".join(lines)


def inputs():
    return _poly()
