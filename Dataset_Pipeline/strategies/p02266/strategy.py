import hypothesis.strategies as st

BS = "\\"

EXAMPLES = [
    BS + BS + "//\n",
    BS + BS + "///" + BS + "_/" + BS + "/" + BS * 4 + "/_/" + BS * 2 + "///__" + BS * 3 + "_" + BS * 2 + "/_" + BS + "/_/" + BS + "\n",
    BS + "\n",
    "/\n",
    "_\n",
    BS + "/" + BS + "/" + BS + "/\n",
    "///" + BS * 3 + "/" + BS + "//" + BS * 5 + "/\n",
    BS * 100 + "/" * 100 + "\n",
    ("/" * 3 + BS * 5 + "_" + "/" * 4) * 10 + "\n",
    "_" * 50 + BS + "_" * 30 + "/" + "_" * 50 + "\n",
]


@st.composite
def _uniform(draw):
    n = draw(st.integers(min_value=1, max_value=300))
    chars = draw(st.lists(st.sampled_from([BS, BS, "/", "/", "_"]), min_size=n, max_size=n))
    return "".join(chars)


@st.composite
def _blocks(draw):
    k = draw(st.integers(min_value=1, max_value=20))
    parts = []
    for _ in range(k):
        d = draw(st.integers(min_value=0, max_value=8))
        u = draw(st.integers(min_value=0, max_value=8))
        f1 = draw(st.integers(min_value=0, max_value=2))
        f2 = draw(st.integers(min_value=0, max_value=2))
        parts.append(BS * d + "_" * f1 + "/" * u + "_" * f2)
    s = "".join(parts)
    if not s:
        s = draw(st.sampled_from([BS, "/", "_"]))
    return s


@st.composite
def _small(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    chars = draw(st.lists(st.sampled_from([BS, "/", "_"]), min_size=n, max_size=n))
    return "".join(chars)


def inputs():
    return st.one_of(_uniform(), _blocks(), _blocks(), _small()).map(lambda s: s + "\n")
