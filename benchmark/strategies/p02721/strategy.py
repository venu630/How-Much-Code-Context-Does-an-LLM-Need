import hypothesis.strategies as st


def _maxwork(S, C):
    # Greedy: the most workdays possible with gap C between them.
    last = -10**9
    cnt = 0
    for i, ch in enumerate(S):
        if ch == 'o' and i > last + C:
            cnt += 1
            last = i
    return cnt


def _fmt(N, K, C, S):
    return f"{N} {K} {C}\n{S}\n"


EXAMPLES = [
    "11 3 2\nooxxxoxxxoo\n",
    "5 2 3\nooxoo\n",
    "5 1 0\nooooo\n",
    "16 4 3\nooxxoxoxxxoxoxxo\n",
    "1 1 0\no\n",
    "1 1 1\no\n",
    "2 1 2\nxo\n",
    "6 3 0\noxoxoo\n",
    _fmt(200, 200, 0, "o" * 200),
    _fmt(200, 67, 2, "o" * 200),
]


@st.composite
def _gen(draw):
    N = draw(st.one_of(st.integers(1, 10), st.integers(1, 60), st.integers(1, 200)))

    # Mostly small gaps, sometimes anything up to N.
    C = draw(st.one_of(st.integers(0, min(N, 3)), st.integers(0, N)))

    # Fraction of 'x' days, in percent.
    pct = draw(st.sampled_from([0, 10, 30, 50, 70, 90]))
    bits = draw(st.lists(st.integers(0, 99), min_size=N, max_size=N))
    S = ''.join('x' if b < pct else 'o' for b in bits)

    # Guarantee at least one workable day.
    if 'o' not in S:
        pos = draw(st.integers(0, N - 1))
        S = S[:pos] + 'o' + S[pos + 1:]

    # K must be achievable, so it is capped by the greedy maximum.
    m = _maxwork(S, C)
    K = draw(st.one_of(st.just(m), st.integers(1, m)))
    return _fmt(N, K, C, S)


def inputs():
    return _gen()
