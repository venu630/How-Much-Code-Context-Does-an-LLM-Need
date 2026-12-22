import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "a+b+c\n(a+b)+c\na- (b-c)+2\n.\n4ab\n(a - b) (0-b+a) - 1a ^ 2 - b ^ 2\n2 b 2 a\n.\n108 a\n2 2 3 3 3 a\n4 a^1 27\n.\n.\n",
    "x\nx\n.\n.\n",
    "0\n0\n1-1\na-a\n.\n.\n",
    "a^9\na^4 a^5\na a a a a a a a a\n.\n.\n",
    "1000000000\n1000 1000 1000\n999999999+1\n.\n.\n",
    "(x^2+5x+4)(x^2+5x+6)+1\n(x^2 + 5x + 5)(x^2+5x+5)\n( x ^ 2 + 5 x + 5 ) ( x^2 +5x+5 )\n.\n.\n",
    "a-b-c\na-(b+c)\n( a - b ) - c\na - (b - c)\n.\nz\n( ( ( z ) ) )\n.\n.\n",
    "ax^2+2bx+c\nc+2bx+ax^2\nx x a + 2 b x + c - 0\n.\n.\n",
]

LIMIT = 10 ** 9


def _bounds(node):
    t = node[0]
    if t == 'num':
        return node[1], {}
    if t == 'var':
        return 1, {node[1]: (node[2] if node[2] is not None else 1)}
    if t == 'sum':
        cs = 0
        ex = {}
        for sub in node[1]:
            r = _bounds(sub)
            if r is None:
                return None
            c, e = r
            cs += c
            for k, v in e.items():
                ex[k] = max(ex.get(k, 0), v)
        if cs > LIMIT:
            return None
        return cs, ex
    # prod
    cs = 1
    ex = {}
    for sub in node[1]:
        r = _bounds(sub)
        if r is None:
            return None
        c, e = r
        cs *= c
        for k, v in e.items():
            ex[k] = ex.get(k, 0) + v
        if cs > LIMIT or any(v > 9 for v in ex.values()):
            return None
    return cs, ex


@st.composite
def _tree(draw, depth=2):
    return _gen_sum(draw, depth)


def _gen_sum(draw, depth):
    k = draw(st.integers(1, 3))
    terms = [_gen_prod(draw, depth) for _ in range(k)]
    ops = [draw(st.sampled_from('+-')) for _ in range(k - 1)]
    return ('sum', terms, ops)


def _gen_prod(draw, depth):
    m = draw(st.integers(1, 3))
    facs = []
    letters = draw(st.sampled_from(["abc", "xyz", "ab", string.ascii_lowercase]))
    for _ in range(m):
        choices = ['num', 'var', 'var']
        if depth > 0:
            choices.append('paren')
        c = draw(st.sampled_from(choices))
        if c == 'num':
            v = draw(st.one_of(st.integers(0, 12), st.integers(0, 1000), st.just(1)))
            facs.append(('num', v))
        elif c == 'var':
            ch = draw(st.sampled_from(letters))
            e = draw(st.one_of(st.none(), st.integers(1, 9)))
            facs.append(('var', ch, e))
        else:
            facs.append(('paren', _gen_sum(draw, depth - 1)))
    return ('prod', facs)


def _valid(tree):
    # convert paren wrappers for bounds
    def strip(n):
        if n[0] == 'paren':
            return strip(n[1])
        if n[0] == 'sum':
            return ('sum', [strip(x) for x in n[1]])
        if n[0] == 'prod':
            return ('prod', [strip(x) for x in n[1]])
        return n
    return _bounds(strip(tree)) is not None


def _sp(draw):
    return draw(st.sampled_from(["", "", "", " ", "  "]))


def _render(draw, node):
    t = node[0]
    if t == 'num':
        return str(node[1])
    if t == 'var':
        s = node[1]
        if node[2] is not None:
            s += _sp(draw) + "^" + _sp(draw) + str(node[2])
        return s
    if t == 'paren':
        return "(" + _sp(draw) + _render(draw, node[1]) + _sp(draw) + ")"
    if t == 'sum':
        out = _render(draw, node[1][0])
        for op, sub in zip(node[2], node[1][1:]):
            out += _sp(draw) + op + _sp(draw) + _render(draw, sub)
        return out
    # prod
    facs = list(node[1])
    if draw(st.booleans()):
        facs = facs[::-1]
    out = ""
    prev_digit_end = False
    for i, f in enumerate(facs):
        s = _render(draw, f)
        starts_digit = f[0] == 'num'
        if i > 0:
            if prev_digit_end and starts_digit:
                out += draw(st.sampled_from([" ", "  "]))
            else:
                out += _sp(draw)
        out += s
        prev_digit_end = f[0] == 'num' or (f[0] == 'var' and f[2] is not None)
    return out


def _tree_strat():
    return st.one_of(_tree(depth=0), _tree(depth=1), _tree(depth=2)).filter(_valid)


@st.composite
def _line(draw, tree):
    for _ in range(4):
        s = _render(draw, tree)
        if len(s) <= 80:
            return s
    return None


@st.composite
def _block(draw):
    for _ in range(5):
        t0 = draw(_tree_strat())
        s0 = draw(_line(t0))
        if s0 is not None:
            break
    else:
        t0 = ('num', 1)
        s0 = "1"
    lines = [s0]
    n = draw(st.integers(1, 4))
    for _ in range(n):
        if draw(st.booleans()):
            s = draw(_line(t0))
        else:
            t = draw(_tree_strat())
            s = draw(_line(t))
        if s is None:
            s = "a+b"
        lines.append(s)
    lines.append(".")
    return lines


@st.composite
def _input(draw):
    nb = draw(st.integers(1, 3))
    out = []
    for _ in range(nb):
        out.extend(draw(_block()))
    out.append(".")
    return "\n".join(out) + "\n"


def inputs():
    return _input()
