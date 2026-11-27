# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 5\n3 2 4 1\n",
    "6 727202214173249351\n6 5 2 5 3 2\n",
    "2 1\n1 1\n",
    "2 1\n2 2\n",
    "2 1000000000000000000\n2 1\n",
    "3 3\n2 3 3\n",
    "5 1000000000000000000\n2 3 4 5 3\n",
    "5 2\n2 3 4 5 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        a = draw(st.lists(st.integers(min_value=1, max_value=n), min_size=n, max_size=n))
    else:
        # chain 1->2->...->t, then t points back somewhere
        t = draw(st.integers(min_value=1, max_value=n))
        a = draw(st.lists(st.integers(min_value=1, max_value=n), min_size=n, max_size=n))
        for i in range(1, t):
            a[i - 1] = i + 1
        a[t - 1] = draw(st.integers(min_value=1, max_value=t))
    kmode = draw(st.integers(min_value=0, max_value=2))
    if kmode == 0:
        k = draw(st.integers(min_value=1, max_value=2 * n + 2))
    elif kmode == 1:
        k = draw(st.integers(min_value=1, max_value=10**18))
    else:
        k = draw(st.sampled_from([1, 10**18, 10**18 - 1, n, n + 1]))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
