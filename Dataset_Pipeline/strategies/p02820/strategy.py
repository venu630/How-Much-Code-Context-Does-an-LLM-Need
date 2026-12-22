from hypothesis import strategies as st


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    k = draw(st.one_of(
        st.just(1),
        st.just(n - 1),
        st.integers(min_value=1, max_value=n - 1),
    ))
    r = draw(st.integers(min_value=1, max_value=10000))
    s = draw(st.integers(min_value=1, max_value=10000))
    p = draw(st.integers(min_value=1, max_value=10000))

    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        # uniform random hands
        t = "".join(draw(st.lists(st.sampled_from("rps"), min_size=n, max_size=n)))
    elif mode == 1:
        # long runs of a single hand
        c = draw(st.sampled_from("rps"))
        t = c * n
    elif mode == 2:
        # a small alphabet of one or two letters
        alph = draw(st.sampled_from(["rp", "rs", "ps", "r", "p", "s"]))
        t = "".join(draw(st.lists(st.sampled_from(alph), min_size=n, max_size=n)))
    else:
        # period-K repeated pattern
        base = "".join(draw(st.lists(st.sampled_from("rps"), min_size=k, max_size=k)))
        t = (base * (n // k + 1))[:n]

    return f"{n} {k}\n{r} {s} {p}\n{t}\n"


def inputs():
    return _gen()


EXAMPLES = [
    "5 2\n8 7 6\nrsrpr\n",
    "7 1\n100 10 1\nssssppr\n",
    "30 5\n325 234 123\nrspsspspsrpspsppprpsprpssprpsr\n",
    "2 1\n1 1 1\nrr\n",
    "2 1\n10000 10000 10000\nps\n",
    "10 9\n3 5 7\nssssssssss\n",
    "200 1\n10000 1 5000\n" + "r" * 200 + "\n",
    "200 7\n123 456 789\n" + ("rpspsrrsp" * 23)[:200] + "\n",
    "199 198\n9999 8888 7777\n" + ("psr" * 67)[:199] + "\n",
]
