# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 5 -1\n",
    "5\n1 1 1 2 0\n",
    "6\n-679 -2409 -3258 3095 -3291 -4462\n",
    "2\n0 0\n",
    "2\n-5000 5000\n",
    "2\n5000 5000\n",
    "4\n-5000 -5000 -5000 -5000\n",
    "200\n" + " ".join(str(5000 if i % 2 == 0 else -5000) for i in range(200)) + "\n",
    "7\n1 2 3 4 5 6 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 200)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        el = st.integers(-5000, 5000)
    elif mode == 1:
        el = st.sampled_from([-5000, 0, 5000, -1, 1])
    else:
        el = st.integers(-3, 3)
    a = draw(st.lists(el, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
