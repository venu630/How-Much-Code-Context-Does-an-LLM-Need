from hypothesis import strategies as st

VARS = list("abcdefghijk")
ATOMS = VARS + ["T", "F"]


@st.composite
def formula(draw, depth):
    if depth <= 0:
        return draw(st.sampled_from(ATOMS))
    kind = draw(st.sampled_from(["atom", "atom", "neg", "bin", "bin", "bin"]))
    if kind == "atom":
        return draw(st.sampled_from(ATOMS))
    if kind == "neg":
        return "-" + draw(formula(depth - 1))
    op = draw(st.sampled_from(["*", "+", "->"]))
    l = draw(formula(depth - 1))
    r = draw(formula(depth - 1))
    return "(" + l + op + r + ")"


@st.composite
def equation(draw):
    d = draw(st.integers(0, 4))
    L = draw(formula(d))
    mode = draw(st.sampled_from(["rand", "same", "demorgan", "imp", "dneg", "comm"]))
    if mode == "rand":
        R = draw(formula(draw(st.integers(0, 4))))
    elif mode == "same":
        R = L
    elif mode == "dneg":
        R = "--" + L
    else:
        A = L
        B = draw(formula(draw(st.integers(0, 2))))
        if mode == "demorgan":
            L = "-(" + A + "+" + B + ")"
            R = "(-" + A + "*-" + B + ")"
        elif mode == "imp":
            L = "(" + A + "->" + B + ")"
            R = "(-" + A + "+" + B + ")"
        else:
            op = draw(st.sampled_from(["*", "+"]))
            L = "(" + A + op + B + ")"
            R = "(" + B + op + A + ")"
    if draw(st.booleans()):
        L, R = R, L
    return L + "=" + R


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 3))
    lines = [draw(equation()) for _ in range(n)]
    return "\n".join(lines) + "\n#\n"


def inputs():
    return _inputs()


EXAMPLES = [
    "-(a+b)=(-a*-b)\n(a->b)=(-a+b)\n((a*T)+b)=(-c+(a*-b))\n#\n",
    "a=a\n#\n",
    "T=F\n#\n",
    "--a=a\n---k=-k\n#\n",
    "(a->b)=(b->a)\n#\n",
    "((a*b)*c)=(a*(b*c))\n(((a+b)+c)+d)=(a+(b+(c+d)))\n#\n",
    "-(((a->b)*(c+-d))->(e*(f+(g->h))))=-(((a->b)*(c+-d))->(e*(f+(g->h))))\n#\n",
    "(a+-a)=T\n(k*-k)=F\n(T->F)=F\n#\n",
    "-(-(i*j)+-(j->k))=((i*j)*(j->k))\n#\n",
]
