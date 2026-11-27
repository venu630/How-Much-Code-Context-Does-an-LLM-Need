# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = (1 << 30) - 1


def _fmt(k, items):
    lines = [f"{len(items)} {k}"]
    for a, b in items:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 5\n3 3\n4 4\n2 5\n",
    "3 6\n3 3\n4 4\n2 5\n",
    "7 14\n10 5\n7 4\n11 4\n9 8\n3 6\n6 2\n8 9\n",
    "1 0\n0 1\n",
    "1 0\n1 1000000000\n",
    "2 1073741823\n1073741823 1000000000\n0 1000000000\n",
    "4 536870912\n536870911 7\n536870912 3\n268435456 5\n1 2\n",
    "5 7\n7 1\n7 1\n7 1\n8 100\n0 2\n",
]


@st.composite
def _gen(draw):
    kmode = draw(st.sampled_from(["small", "full", "pow2", "pow2m1"]))
    if kmode == "small":
        k = draw(st.integers(0, 63))
    elif kmode == "full":
        k = draw(st.integers(0, MAXV))
    elif kmode == "pow2":
        k = 1 << draw(st.integers(0, 29))
    else:
        k = (1 << draw(st.integers(0, 30))) - 1
    n = draw(st.integers(1, 200))
    small = kmode == "small"
    items = []
    for _ in range(n):
        how = draw(st.sampled_from(["subset", "near", "rand", "lowbits"]))
        if how == "subset":
            a = k & draw(st.integers(0, MAXV))
        elif how == "near":
            a = max(0, min(MAXV, k + draw(st.integers(-3, 3))))
        elif how == "lowbits":
            a = draw(st.integers(0, 63))
        else:
            a = draw(st.integers(0, 127 if small else MAXV))
        b = draw(st.one_of(st.integers(1, 10), st.integers(1, 10**9)))
        items.append((a, b))
    return _fmt(k, items)


def inputs():
    return _gen()
