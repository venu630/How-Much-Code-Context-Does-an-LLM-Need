# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\nWEEWW\n",
    "12\nWEWEWEEEWWWE\n",
    "8\nWWWWWEEE\n",
    "2\nEW\n",
    "2\nWE\n",
    "2\nEE\n",
    "3\nWWW\n",
    "200\n" + "EW" * 100 + "\n",
    "200\n" + "W" * 100 + "E" * 100 + "\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from("EW"), min_size=n, max_size=n)))
    elif mode == 1:
        c = draw(st.sampled_from("EW"))
        s = c * n
    else:
        k = draw(st.integers(0, n))
        a, b = draw(st.sampled_from([("W", "E"), ("E", "W")]))
        s = a * k + b * (n - k)
    return f"{n}\n{s}\n"

def inputs():
    return _gen()
