# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 7\n2 0\n3 2\n0 3\n",
    "1 3\n0 3\n",
    "5 21600\n2 14\n3 22\n1 3\n1 10\n1 9\n",
    "7 57\n0 25\n3 10\n2 4\n5 15\n3 22\n2 14\n1 15\n",
    "1 0\n0 0\n",
    "1 1000000000\n1000000000 1000000000\n",
    "4 1000000000\n0 0\n0 0\n0 0\n0 0\n",
    "3 1000000000\n1 0\n1 0\n1 0\n",
    "2 5\n0 1000000000\n1000000000 0\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    T = draw(st.one_of(
        st.integers(min_value=0, max_value=50),
        st.integers(min_value=0, max_value=10**9),
        st.just(10**9),
    ))
    mode = draw(st.sampled_from(["small", "big", "mixed", "zeroa"]))

    def val(kind):
        if kind == "small":
            return st.integers(min_value=0, max_value=10)
        if kind == "big":
            return st.integers(min_value=0, max_value=10**9)
        return st.one_of(st.integers(min_value=0, max_value=5),
                         st.integers(min_value=0, max_value=10**9),
                         st.just(10**9))

    lines = [f"{n} {T}"]
    for _ in range(n):
        if mode == "zeroa":
            a = draw(st.one_of(st.just(0), st.integers(min_value=0, max_value=3)))
            b = draw(val("mixed"))
        else:
            a = draw(val(mode))
            b = draw(val(mode))
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
