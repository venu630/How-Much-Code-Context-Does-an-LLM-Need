# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(H, W, K, rows):
    return "%d %d %d\n" % (H, W, K) + "".join(r + "\n" for r in rows)


EXAMPLES = [
    _fmt(1, 1, 1, ["5"]),
    _fmt(3, 3, 3, ["123", "456", "789"]),
    _fmt(4, 4, 2, ["1122", "2211", "1212", "3333"]),
    _fmt(2, 3, 3, ["111", "111"]),
    _fmt(10, 10, 3, ["1" * 10] * 10),
    _fmt(10, 10, 2, ["1212121212", "2121212121"] * 5),
    _fmt(5, 5, 4, ["11111", "22222", "33333", "44444", "55555"]),
    _fmt(6, 5, 3, ["12341", "11234", "22113", "33211", "11122", "23111"]),
    _fmt(3, 2, 2, ["12", "21", "12"]),
]


@st.composite
def _gen(draw):
    H = draw(st.integers(1, 10))
    W = draw(st.integers(1, 10))
    K = draw(st.integers(1, W))
    if draw(st.booleans()):
        K = min(W, draw(st.sampled_from([2, 3])))
        K = max(K, 1)
    maxd = draw(st.integers(1, 9))
    digits = "123456789"[:maxd]
    rows = []
    for _ in range(H):
        row = draw(st.text(alphabet=digits, min_size=W, max_size=W))
        rows.append(row)
    return _fmt(H, W, K, rows)


def inputs():
    return _gen()
