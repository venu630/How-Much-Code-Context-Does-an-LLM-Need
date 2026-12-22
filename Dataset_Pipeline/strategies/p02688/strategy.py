# MASK_UNREACHABLE
import hypothesis.strategies as st


@st.composite
def _case(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    k = draw(st.integers(min_value=1, max_value=60))
    lines = [f"{n} {k}"]
    for _ in range(k):
        mode = draw(st.sampled_from(["small", "any", "full"]))
        if mode == "full":
            s = list(range(1, n + 1))
        else:
            maxd = n if mode == "any" else min(n, 3)
            s = draw(st.lists(st.integers(min_value=1, max_value=n),
                              min_size=1, max_size=maxd, unique=True))
            s.sort()
        lines.append(str(len(s)))
        lines.append(" ".join(map(str, s)))
    return "\n".join(lines) + "\n"


def inputs():
    return _case()


EXAMPLES = [
    "3 2\n2\n1 3\n1\n3\n",
    "3 3\n1\n3\n1\n3\n1\n3\n",
    "1 1\n1\n1\n",
    "100 1\n1\n50\n",
    "5 1\n5\n1 2 3 4 5\n",
    "100 1\n100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "100 100\n" + "".join("1\n%d\n" % (i % 100 + 1) for i in range(100)),
    "4 2\n1\n1\n1\n4\n",
]
