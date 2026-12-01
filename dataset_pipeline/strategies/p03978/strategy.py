import itertools
from hypothesis import strategies as st

COLS = tuple(itertools.product('.#', repeat=2))


class _End(Exception):
    pass


def _simulate(up, lo):
    """Run the reference program's query sequence against the hidden board
    and return the full stdin text: N, then one response per query."""
    N = len(up)
    resps = []

    def q(S, T):
        L = len(S)
        if L == N and S == up and T == lo:
            resps.append('end')
            raise _End()
        if L <= N:
            for i in range(N - L + 1):
                if up[i:i + L] == S and lo[i:i + L] == T:
                    resps.append('T')
                    return 'T'
        resps.append('F')
        return 'F'

    try:
        # find_some_col
        S = T = None
        for s, t in COLS:
            if q(s, t) == 'T':
                S, T = s, t
                break

        # extend_left
        while True:
            flag = False
            for s, t in COLS:
                if q(s + S, t + T) == 'T':
                    S, T = s + S, t + T
                    flag = True
                    break
            if not flag:
                break

        # extend_right
        while True:
            flag = False
            for s, t in COLS:
                if q(S + s, T + t) == 'T':
                    S, T = S + s, T + t
                    flag = True
                    break
            if not flag:
                break
    except _End:
        pass

    return str(N) + '\n' + ''.join(r + '\n' for r in resps)


def _row(n, mode, k):
    if mode == 0:
        return '.' * n
    if mode == 1:
        return '#' * n
    return ''.join('#' if (i * 7 + k) % 5 < 2 else '.' for i in range(n))


EXAMPLES = [
    _simulate('.#.', '...'),
    _simulate('.', '.'),
    _simulate('#', '#'),
    _simulate('..', '.#'),
    _simulate('.' * 100, '.' * 100),
    _simulate('#' * 50 + '.' * 50, '.' * 50 + '#' * 50),
    _simulate(''.join('#' if (i * i) % 7 < 3 else '.' for i in range(100)),
              ''.join('.' if (i * 3) % 5 < 2 else '#' for i in range(100))),
    _simulate('...#', '...#'),
    _simulate('#....', '#....'),
]


@st.composite
def _board(draw):
    N = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 100)))
    style = draw(st.integers(0, 3))
    if style == 0:
        up = ''.join(draw(st.lists(st.sampled_from('.#'), min_size=N, max_size=N)))
        lo = ''.join(draw(st.lists(st.sampled_from('.#'), min_size=N, max_size=N)))
    elif style == 1:
        # Mostly uniform board with a few flipped cells.
        base_u = draw(st.sampled_from('.#'))
        base_l = draw(st.sampled_from('.#'))
        u = [base_u] * N
        l = [base_l] * N
        flips = draw(st.lists(st.tuples(st.integers(0, N - 1), st.booleans()), max_size=4))
        for idx, row in flips:
            if row:
                u[idx] = '#' if u[idx] == '.' else '.'
            else:
                l[idx] = '#' if l[idx] == '.' else '.'
        up = ''.join(u)
        lo = ''.join(l)
    elif style == 2:
        # Biased random board.
        p = draw(st.integers(1, 9))
        cells = draw(st.lists(st.integers(0, 9), min_size=2 * N, max_size=2 * N))
        up = ''.join('#' if c < p else '.' for c in cells[:N])
        lo = ''.join('#' if c < p else '.' for c in cells[N:])
    else:
        # Periodic board.
        per = draw(st.integers(1, 4))
        pu = ''.join(draw(st.lists(st.sampled_from('.#'), min_size=per, max_size=per)))
        pl = ''.join(draw(st.lists(st.sampled_from('.#'), min_size=per, max_size=per)))
        up = (pu * (N // per + 1))[:N]
        lo = (pl * (N // per + 1))[:N]
    return _simulate(up, lo)


def inputs():
    return _board()
