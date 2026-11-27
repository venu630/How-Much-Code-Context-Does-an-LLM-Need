import hypothesis.strategies as st

EXAMPLES = [
    "8 3 1 8\n3 5 1\n",
    "9 2 1 9\n5 1\n",
    "9 2 1 9\n5 9\n",
    "11 16 8 1\n1 1 5 1 11 4 5 2 5 3 3 3 5 5 6 7\n",
    "1 1 1 1\n1\n",
    "1 3 1 1\n1 1 1\n",
    "5 1 2 4\n3\n",
    "200000 5 1 200000\n200000 1 200000 1 100000\n",
    "10 6 5 5\n1 10 1 10 5 5\n",
    "2 200 1 2\n" + " ".join(str(1 + (i % 2)) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    if big:
        N = draw(st.integers(1, 200000))
    else:
        N = draw(st.integers(1, 20))
    Q = draw(st.one_of(st.integers(2, 10), st.integers(2, 200), st.just(1)))
    A = draw(st.integers(1, N))
    B = draw(st.integers(1, N))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        xs = draw(st.lists(st.integers(1, N), min_size=Q, max_size=Q))
    elif mode == 1:
        pool = draw(st.lists(st.integers(1, N), min_size=1, max_size=4))
        xs = draw(st.lists(st.sampled_from(pool), min_size=Q, max_size=Q))
    else:
        ends = [1, N, A, B]
        xs = draw(st.lists(st.one_of(st.sampled_from(ends), st.integers(1, N)),
                           min_size=Q, max_size=Q))
    return f"{N} {Q} {A} {B}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
