import string
import hypothesis.strategies as st

BASE = "=+-*()01"
LETTERS = string.ascii_letters

EXAMPLES = [
    "ACM\n",
    "icpc\n",
    "BAYL0R\n",
    "-AB+AC-A\n",
    "abcdefghi\n",
    "111-10=1+10*10\n",
    "0=10-1\n",
    "(-(1))=-(-(-1))\n",
    "a(b)=-c\n",
    "-(1+1)*(10-1)=--(-110)+0*(1)\n",
]


@st.composite
def number(draw):
    if draw(st.booleans()):
        return "0"
    k = draw(st.integers(0, 3))
    return "1" + "".join(draw(st.sampled_from("01")) for _ in range(k))


def gen_E(draw, depth):
    n = draw(st.integers(1, 3 if depth > 0 else 1))
    parts = [gen_T(draw, depth)]
    for _ in range(n - 1):
        parts.append(draw(st.sampled_from("+-")))
        parts.append(gen_T(draw, depth))
    return "".join(parts)


def gen_T(draw, depth):
    n = draw(st.integers(1, 2 if depth > 0 else 1))
    parts = [gen_F(draw, depth)]
    for _ in range(n - 1):
        parts.append("*")
        parts.append(gen_F(draw, depth))
    return "".join(parts)


def gen_F(draw, depth):
    choice = draw(st.integers(0, 4)) if depth > 0 else 0
    if choice in (0, 1):
        return draw(number())
    if choice == 2:
        return "-" + gen_F(draw, depth - 1)
    return "(" + gen_E(draw, depth - 1) + ")"


@st.composite
def equation(draw):
    depth = draw(st.integers(0, 3))
    left = gen_E(draw, depth)
    if draw(st.booleans()):
        right = gen_E(draw, depth)
    else:
        right = draw(number())
    eq = left + "=" + right
    if len(eq) > 31:
        eq = eq[:31]
    return eq


@st.composite
def encrypt(draw, eq):
    chars = sorted(set(eq))
    chosen = [c for c in chars if draw(st.integers(0, 2)) > 0]
    letters = draw(st.lists(st.sampled_from(LETTERS), min_size=len(chosen),
                            max_size=len(chosen), unique=True))
    mp = dict(zip(chosen, letters))
    out = []
    for c in eq:
        if c in mp and draw(st.integers(0, 3)) > 0:
            out.append(mp[c])
        else:
            out.append(c)
    return "".join(out)


@st.composite
def structured(draw):
    eq = draw(equation())
    s = draw(encrypt(eq))
    return s


@st.composite
def random_str(draw):
    nletters = draw(st.integers(0, 9))
    letters = draw(st.lists(st.sampled_from(LETTERS), min_size=nletters,
                            max_size=nletters, unique=True))
    alphabet = list(BASE) + letters + ["-", "(", ")", "="]
    n = draw(st.integers(1, 31))
    s = "".join(draw(st.sampled_from(alphabet)) for _ in range(n))
    return s


@st.composite
def biased(draw):
    # small strings with one '=' and negation/parentheses
    pieces = draw(st.lists(st.sampled_from(["-", "(", ")", "0", "1", "a", "b", "c", "X", "+", "*"]),
                           min_size=0, max_size=12))
    pos = draw(st.integers(0, len(pieces)))
    pieces.insert(pos, draw(st.sampled_from(["=", "E"])))
    s = "".join(pieces)
    return s[:31]


def inputs():
    return st.one_of(
        structured(), structured(), structured(),
        biased(), random_str(),
    ).map(lambda s: s + "\n")
