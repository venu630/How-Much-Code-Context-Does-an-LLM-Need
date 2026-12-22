import math
import string
import itertools
from hypothesis import strategies as st


def _passes_checks(S):
    N = len(S)
    if S[N - 1] == '1' or S[0] != '1' or S[N - 2] != '1':
        return False
    for i in range(N // 2):
        if S[i] != S[N - 2 - i]:
            return False
    return True


def _safe(S):
    """Return True if the reference program would not crash on S."""
    N = len(S)
    if not _passes_checks(S):
        return True
    comp = [0, N - 2]
    for i in range(2, N // 2 + 1):
        if S[i - 1] == '0':
            continue
        c = 0
        while c < i:
            if not comp:
                return False
            comp.sort()
            c = comp.pop(0)
        # l = chs[:i] has length i (c >= i), pop ok
        if c - i < 1:
            return False
        comp.append(i - 1)
        comp.append(c - i - 1)
    return True


def _build(N, A):
    s = ['0'] * (N + 1)  # 1-indexed
    s[1] = '1'
    s[N - 1] = '1'
    for k in A:
        s[k] = '1'
        s[N - k] = '1'
    s[N] = '0'
    return ''.join(s[1:])


EXAMPLES = [
    "1111\n",
    "1110\n",
    "1010\n",
    "10\n",
    "110\n",
    "1100\n",
    "11001000000000100110\n",
    "1001010010\n",
    "1000100010\n",
    "1" + "0" * 197 + "10\n",
    "111" + "0" * 193 + "1110\n",
]


@st.composite
def _valid(draw):
    N = draw(st.one_of(st.integers(4, 30), st.integers(4, 200)))
    c = N - 2
    A = []
    p = draw(st.sampled_from([0.1, 0.3, 0.6, 0.9]))
    flags = draw(st.lists(st.floats(0, 1), min_size=N // 2 + 1, max_size=N // 2 + 1))
    for i in range(2, N // 2 + 1):
        if flags[i] < p and c >= i + 1:
            A.append(i)
            c -= i + 1
    s = _build(N, A)
    if not _safe(s):
        s = _build(N, [])
    return s + "\n"


@st.composite
def _random(draw):
    N = draw(st.integers(2, 60))
    s = ''.join(draw(st.lists(st.sampled_from('01'), min_size=N, max_size=N)))
    if not _safe(s):
        s = '1' * N
    return s + "\n"


@st.composite
def _almost(draw):
    # Valid structure then a mutation that likely triggers -1
    N = draw(st.integers(2, 100))
    s = list(_build(N, []))
    pos = draw(st.integers(0, N - 1))
    s[pos] = '1' if s[pos] == '0' else '0'
    s = ''.join(s)
    if not _safe(s):
        s = '1' * N
    return s + "\n"


def inputs():
    return st.one_of(
        _valid(), _valid(), _valid(), _valid(),
        _random(),
        _almost(),
    )
