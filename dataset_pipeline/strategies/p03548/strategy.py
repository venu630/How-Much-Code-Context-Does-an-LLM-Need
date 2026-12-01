# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "13 3 1\n",
    "12 3 1\n",
    "100000 1 1\n",
    "64146 123 456\n",
    "64145 123 456\n",
    "3 1 1\n",
    "100000 99998 1\n",
    "100000 1 49999\n",
    "100000 100000 0\n".replace("100000 100000 0", "100000 2 49999"),
    "7 2 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        y = draw(st.integers(1, 20))
        z = draw(st.integers(1, 20))
        x = draw(st.integers(y + 2 * z, min(100000, y + 2 * z + 200)))
    elif mode == 1:
        y = draw(st.integers(1, 100000))
        z = draw(st.integers(1, 100000))
        if y + 2 * z > 100000:
            z = max(1, (100000 - y) // 2)
            if y + 2 * z > 100000:
                y = 100000 - 2 * z
        x = draw(st.integers(y + 2 * z, 100000))
    elif mode == 2:
        # exact boundary: k people fit exactly, or just one short
        y = draw(st.integers(1, 1000))
        z = draw(st.integers(1, 1000))
        kmax = (100000 - z) // (y + z)
        k = draw(st.integers(1, max(1, kmax)))
        x = k * y + (k + 1) * z
        if draw(st.booleans()) and x - 1 >= y + 2 * z:
            x -= 1
    else:
        x = draw(st.integers(3, 100000))
        y = draw(st.integers(1, x - 2))
        z = draw(st.integers(1, (x - y) // 2))
    return f"{x} {y} {z}\n"


def inputs():
    return _gen()
