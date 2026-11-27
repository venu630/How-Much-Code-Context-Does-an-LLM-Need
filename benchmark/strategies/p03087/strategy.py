# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "8 3\nACACTACG\n3 7\n2 3\n1 8\n",
    "2 1\nAC\n1 2\n",
    "2 1\nCA\n1 2\n",
    "2 2\nGT\n1 2\n1 2\n",
    "10 4\nACACACACAC\n1 10\n2 9\n1 2\n9 10\n",
    "6 3\nAAAAAA\n1 6\n2 3\n5 6\n",
    "7 3\nCCCCCCC\n1 7\n3 4\n6 7\n",
    "12 5\nTACGACCAGTAC\n1 12\n2 3\n3 4\n10 12\n4 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = "AC"
    elif mode == 1:
        alpha = "ACGT"
    elif mode == 2:
        alpha = "AACCGT"
    else:
        alpha = None
    if alpha is None:
        reps = (n + 1) // 2
        s = "AC" * reps
        s = list(s[:n])
        k = draw(st.integers(0, min(10, n)))
        for _ in range(k):
            idx = draw(st.integers(0, n - 1))
            s[idx] = draw(st.sampled_from("ACGT"))
        s = "".join(s)
    else:
        s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    q = draw(st.integers(min_value=1, max_value=200))
    lines = []
    for _ in range(q):
        l = draw(st.integers(1, n - 1))
        r = draw(st.integers(l + 1, n))
        lines.append(f"{l} {r}")
    return f"{n} {q}\n{s}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
