import hypothesis.strategies as st

EXAMPLES = [
    "5\n4 2 6 3 5\n1 1 1 1 1\n",
    "4\n100 0 100 0\n0 100 0 100\n",
    "14\n4839 5400 6231 5800 6001 5200 6350 7133 7986 8012 7537 7013 6477 5912\n34 54 61 32 52 61 21 43 65 12 45 21 1 4\n",
    "10\n470606482521 533212137322 116718867454 746976621474 457112271419 815899162072 641324977314 88281100571 9231169966 455007126951\n26 83 30 59 100 88 84 91 54 61\n",
    "2\n0 0\n0 0\n",
    "2\n1000000000000 0\n100 100\n",
    "3\n5 5 5\n0 0 0\n",
    "8\n1 2 3 4 5 6 7 8\n0 0 0 0 0 0 0 0\n",
    "200\n" + " ".join(str((i * 7919) % 1000000000001) for i in range(200)) + "\n" + " ".join(str(i % 101) for i in range(200)) + "\n",
    "150\n" + " ".join(str(10**12 - (i * 37) % 1000) for i in range(150)) + "\n" + " ".join("1" for _ in range(150)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 60), st.integers(100, 200)))
    amode = draw(st.sampled_from(["small", "mid", "big", "const", "mountain"]))
    if amode == "small":
        a = draw(st.lists(st.integers(0, 10), min_size=n, max_size=n))
    elif amode == "mid":
        a = draw(st.lists(st.integers(0, 10000), min_size=n, max_size=n))
    elif amode == "big":
        a = draw(st.lists(st.integers(0, 10**12), min_size=n, max_size=n))
    elif amode == "const":
        v = draw(st.integers(0, 10**12))
        a = [v] * n
    else:
        base = draw(st.integers(0, 10**6))
        step = draw(st.integers(0, 10**5))
        peak = draw(st.integers(0, n - 1))
        a = [min(10**12, base + step * (n - abs(i - peak))) for i in range(n)]
    bmode = draw(st.sampled_from(["zero", "small", "full", "max"]))
    if bmode == "zero":
        b = [0] * n
    elif bmode == "small":
        b = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
    elif bmode == "full":
        b = draw(st.lists(st.integers(0, 100), min_size=n, max_size=n))
    else:
        b = [100] * n
    return f"{n}\n{' '.join(map(str, a))}\n{' '.join(map(str, b))}\n"


def inputs():
    return _gen()
