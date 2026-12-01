import hypothesis.strategies as st

def _primes(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(n + 1) if s[i]]

PRIMES = _primes(199)

def _fmt(p, a):
    return f"{p}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "2\n1 0\n",
    "3\n0 0 0\n",
    "5\n0 1 0 1 0\n",
    "2\n1 1\n",
    "2\n0 1\n",
    _fmt(3, [1, 1, 1]),
    _fmt(7, [0, 0, 0, 0, 0, 0, 1]),
    _fmt(199, [1] * 199),
    _fmt(197, [(i * i) % 3 % 2 for i in range(197)]),
    _fmt(13, [1] + [0] * 12),
]

@st.composite
def _gen(draw):
    small = [p for p in PRIMES if p <= 13]
    p = draw(st.one_of(st.sampled_from(small), st.sampled_from(PRIMES)))
    mode = draw(st.sampled_from(["random", "random", "random", "allone", "allzero", "single"]))
    if mode == "allone":
        a = [1] * p
    elif mode == "allzero":
        a = [0] * p
    elif mode == "single":
        k = draw(st.integers(0, p - 1))
        a = [0] * p
        a[k] = 1
    else:
        a = draw(st.lists(st.integers(0, 1), min_size=p, max_size=p))
        if all(x == 0 for x in a):
            k = draw(st.integers(0, p - 1))
            a[k] = 1
    return _fmt(p, a)

def inputs():
    return _gen()
