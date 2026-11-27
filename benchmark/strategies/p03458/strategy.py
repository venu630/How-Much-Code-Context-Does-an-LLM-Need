from hypothesis import strategies as st

EXAMPLES = [
    "4 3\n0 1 W\n1 2 W\n5 3 B\n5 4 B\n",
    "2 1000\n0 0 B\n0 1 W\n",
    "6 2\n1 2 B\n2 1 W\n2 2 B\n1 0 B\n0 6 W\n4 5 W\n",
    "1 1\n0 0 B\n",
    "1 1\n1000000000 1000000000 W\n",
    "3 1\n0 0 B\n0 1 B\n1 0 W\n",
    "4 5\n0 0 W\n9 9 B\n10 10 W\n1000000000 999999999 B\n",
    "5 7\n6 6 W\n7 7 W\n13 13 B\n14 0 B\n0 14 W\n",
    "2 1000\n999 999 W\n1000 1000 W\n",
]


@st.composite
def _gen(draw):
    K = draw(st.one_of(st.integers(1, 5), st.integers(1, 50), st.integers(1, 300)))
    mode = draw(st.sampled_from(["small", "mod", "big", "mixed"]))
    lim_small = max(3, 4 * K)

    def coord():
        if mode == "small":
            return st.integers(0, lim_small)
        if mode == "big":
            return st.integers(0, 10**9)
        if mode == "mod":
            return st.integers(0, 10**9 // (2 * K)).flatmap(
                lambda q: st.integers(0, 2 * K - 1).map(
                    lambda r: min(10**9, q * 2 * K + r)))
        return st.one_of(st.integers(0, lim_small),
                         st.integers(10**9 - lim_small, 10**9),
                         st.integers(0, 10**9))

    pt = st.tuples(coord(), coord(), st.sampled_from("BW"))
    n_max = 200
    pts = draw(st.lists(pt, min_size=1, max_size=n_max,
                        unique_by=lambda t: (t[0], t[1])))
    lines = [f"{len(pts)} {K}"] + [f"{x} {y} {c}" for x, y, c in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
