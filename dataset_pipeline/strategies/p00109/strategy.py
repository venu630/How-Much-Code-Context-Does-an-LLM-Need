import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10**9


def _num_strategy():
    return st.one_of(
        st.integers(min_value=0, max_value=9),
        st.integers(min_value=0, max_value=100),
        st.integers(min_value=0, max_value=100000),
        st.integers(min_value=0, max_value=LIM),
    )


def _gen(draw, depth):
    # returns (string, value, kind) kind: 'atom', 'add', 'mul'
    if depth <= 0 or draw(st.integers(min_value=0, max_value=9)) < 3:
        v = draw(_num_strategy())
        s = str(v)
        if depth > 0 and draw(st.integers(min_value=0, max_value=9)) == 0:
            s = "(" + s + ")"
        return (s, v, 'atom')
    op = draw(st.sampled_from(['+', '-', '*', '/']))
    ls, lv, lk = _gen(draw, depth - 1)
    rs, rv, rk = _gen(draw, depth - 1)
    if op in '+-':
        if rk == 'add':
            rs = "(" + rs + ")"
        if op == '+':
            v = lv + rv
        else:
            v = lv - rv
        kind = 'add'
    else:
        if lk == 'add':
            ls = "(" + ls + ")"
        if rk != 'atom':
            rs = "(" + rs + ")"
        if op == '*':
            v = lv * rv
        else:
            if rv == 0:
                v = None
            else:
                v = lv // rv
        kind = 'mul'
    if v is None or abs(v) > LIM:
        w = draw(st.integers(min_value=0, max_value=1000))
        return (str(w), w, 'atom')
    s = ls + op + rs
    if draw(st.integers(min_value=0, max_value=7)) == 0:
        s = "(" + s + ")"
        kind = 'atom'
    if len(s) > 95:
        w = draw(st.integers(min_value=0, max_value=1000))
        return (str(w), w, 'atom')
    return (s, v, kind)


@st.composite
def _expr(draw):
    depth = draw(st.integers(min_value=0, max_value=6))
    s, v, k = _gen(draw, depth)
    return s + "="


@st.composite
def _inputs(draw):
    exprs = draw(st.lists(_expr(), min_size=1, max_size=10))
    return str(len(exprs)) + "\n" + "\n".join(exprs) + "\n"


def inputs():
    return _inputs()


EXAMPLES = [
    "2\n4-2*3=\n4*(8+4+3)=\n",
    "1\n0=\n",
    "1\n(((5)))=\n",
    "3\n1000000000=\n1000000000-1000000000*1=\n(1000000000/7)*7=\n",
    "4\n7/2=\n(3-10)/2=\n2*(3+(4-1)*5)/3=\n((1+2)*(3+4))-((5*6)/(7-2))=\n",
    "2\n1+2+3+4+5+6+7+8+9+10-11-12-13-14-15-16-17-18-19-20=\n((((((((((1))))))))))+((((((((((2))))))))))=\n",
    "3\n100/10/2*3=\n(100-(50-(25-(12-(6-(3-1))))))=\n0*999999999+(8)=\n",
    "1\n(2*(3*(4*(5*(6*(7*(8*(9*(10)))))))))/(1+1)=\n",
]
