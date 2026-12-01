# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n50 100 80 120 80\n",
    "1 1\n1000\n",
    "1 1\n1\n",
    "2 1\n1000 1\n",
    "200 200\n" + " ".join(["1000"] * 200) + "\n",
    "200 1\n" + " ".join(str(1000 - i) for i in range(200)) + "\n",
    "10 5\n" + " ".join(str((i % 3) + 1) for i in range(10)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.integers(min_value=1, max_value=n))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        p = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == 1:
        p = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    else:
        p = draw(st.lists(st.sampled_from([1, 1000]), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, p)) + "\n"


def inputs():
    return _gen()
