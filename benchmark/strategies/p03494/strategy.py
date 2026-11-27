# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n8 12 40\n",
    "4\n5 6 8 10\n",
    "6\n382253568 723152896 37802240 379425024 404894720 471526144\n",
    "1\n1\n",
    "1\n536870912\n",
    "1\n1000000000\n",
    "2\n536870912 536870912\n",
    "200\n" + " ".join(["1000000000"] * 200) + "\n",
    "200\n" + " ".join([str(2 ** (i % 30)) for i in range(200)]) + "\n",
]


@st.composite
def _val(draw, base_k):
    k = draw(st.integers(min_value=base_k, max_value=29))
    maxodd = (10**9) // (2**k)
    if maxodd < 1:
        k = 29
        maxodd = 1
    o = draw(st.integers(min_value=0, max_value=(maxodd - 1) // 2))
    return (2 * o + 1) * (2**k)


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        base = draw(st.integers(0, 29))
        vals = draw(st.lists(_val(base), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
