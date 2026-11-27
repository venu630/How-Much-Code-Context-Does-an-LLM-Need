import hypothesis.strategies as st

ATOMS = ['0', '1', '2', 'P', 'Q', 'R']


def _gen(draw, depth):
    # Choose a node kind; bias toward '+' so expr's while-loop body runs often.
    if depth <= 0:
        kind = draw(st.sampled_from(['atom', 'atom', 'neg']))
    else:
        kind = draw(st.sampled_from(['atom', 'neg', 'plus', 'plus', 'plus', 'times']))
    if kind == 'atom':
        return draw(st.sampled_from(ATOMS))
    if kind == 'neg':
        if depth <= 0:
            return '-' + draw(st.sampled_from(ATOMS))
        return '-' + _gen(draw, depth - 1)
    left = _gen(draw, depth - 1)
    right = _gen(draw, depth - 1)
    op = '+' if kind == 'plus' else '*'
    return '(' + left + op + right + ')'


@st.composite
def formula(draw):
    depth = draw(st.integers(min_value=0, max_value=5))
    f = _gen(draw, depth)
    if len(f) > 80:
        # Fall back to a small disjunction so the line stays within the limit.
        a = draw(st.sampled_from(ATOMS))
        b = draw(st.sampled_from(ATOMS))
        f = '(' + a + '+-' + b + ')'
    return f


@st.composite
def _inputs(draw):
    lines = draw(st.lists(formula(), min_size=1, max_size=10))
    return '\n'.join(lines) + '\n.\n'


def inputs():
    return _inputs()


EXAMPLES = [
    "(P*Q)\n(--R+(P*Q))\n(P*-P)\n2\n1\n(-1+(((---P+Q)*(--Q+---R))*(-R+-P)))\n.\n",
    "P\n.\n",
    "(P+Q)\n(P+-Q)\n(-P+-R)\n.\n",
    "0\n1\n2\nP\nQ\nR\n-0\n-1\n-2\n.\n",
    "((P+Q)+R)\n(P+(Q+R))\n(((P+Q)+(R+P))+((Q+R)+(P+Q)))\n.\n",
    "------------------------------------------------------------------------------P\n.\n",
    "((((P+Q)*(R+-P))+((Q*R)+-(P+2)))+(((1+R)*-(Q*P))+((-R+0)*(P+-Q))))\n(1+1)\n(0+2)\n.\n",
    "(-(P+Q)*-(Q+R))\n(P*(Q*R))\n-(P+(Q+(R+(P+(Q+(R+(P+(Q+(R+0)))))))))\n.\n",
]
