# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(h, w, a):
    return f"{h} {w}\n{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "2 2\n3\n2 1 1\n",
    "3 5\n5\n1 2 3 4 5\n",
    "1 1\n1\n1\n",
    _fmt(1, 100, [100]),
    _fmt(100, 1, [1] * 100),
    _fmt(10, 20, [1] * 200),
    _fmt(20, 10, [50, 50, 99, 1]),
    _fmt(100, 2, [1, 199]),
    _fmt(7, 3, [21]),
]


@st.composite
def _gen(draw):
    h = draw(st.integers(min_value=1, max_value=100))
    max_w = max(1, min(100, 400 // h))
    w = draw(st.integers(min_value=1, max_value=max_w))
    total = h * w
    max_n = min(total, 200)
    n = draw(st.integers(min_value=1, max_value=max_n))
    if n == 1:
        a = [total]
    elif n == total:
        a = [1] * total
    else:
        cuts = draw(
            st.lists(
                st.integers(min_value=1, max_value=total - 1),
                min_size=n - 1,
                max_size=n - 1,
                unique=True,
            )
        )
        cuts = sorted(cuts)
        pts = [0] + cuts + [total]
        a = [pts[i + 1] - pts[i] for i in range(n)]
    return _fmt(h, w, a)


def inputs():
    return _gen()
