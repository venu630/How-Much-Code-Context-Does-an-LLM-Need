# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n10 10\n20 20\n30 30\n",
    "3\n20 10\n20 20\n20 30\n",
    "6\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n",
    "1\n1 1\n",
    "1\n1000000000 1\n",
    "2\n1000000000 1000000000\n1 1\n",
    "4\n5 3\n3 5\n7 7\n1 9\n",
    "200\n" + "".join(f"{1000000000 - i} {i + 1}\n" for i in range(200)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "large", "mixed"]))
    if mode == "small":
        v = st.integers(min_value=1, max_value=10)
    elif mode == "large":
        v = st.integers(min_value=10**9 - 10, max_value=10**9)
    else:
        v = st.one_of(
            st.integers(min_value=1, max_value=10**9),
            st.sampled_from([1, 10**9]),
        )
    lines = [str(n)]
    for _ in range(n):
        a = draw(v)
        b = draw(v)
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
