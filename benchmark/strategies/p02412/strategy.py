# MASK_UNREACHABLE
import hypothesis.strategies as st


EXAMPLES = [
    "5 9\n0 0\n",
    "3 6\n0 0\n",
    "3 0\n0 0\n",
    "100 300\n0 0\n",
    "100 297\n100 150\n100 6\n100 0\n0 0\n",
    "3 5\n3 7\n4 9\n4 7\n0 0\n",
    "50 75\n99 150\n10 27\n10 28\n0 0\n",
    "100 151\n0 0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(3, 100), st.sampled_from([3, 4, 5, 100])))
    mode = draw(st.integers(0, 5))
    if mode == 0:
        x = draw(st.integers(0, 300))
    elif mode == 1:
        x = draw(st.sampled_from([0, 300, 6, 5, 7, 3 * n - 3, 3 * n - 2, 3 * n - 4]))
        x = max(0, min(300, x))
    else:
        x = draw(st.integers(6, 3 * n - 3))
    return (n, x)


@st.composite
def _input(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=15))
    lines = ["%d %d" % (n, x) for n, x in ds]
    lines.append("0 0")
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
