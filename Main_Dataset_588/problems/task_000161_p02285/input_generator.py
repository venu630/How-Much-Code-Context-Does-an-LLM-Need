import hypothesis.strategies as st

SAMPLE = """18
insert 8
insert 2
insert 3
insert 7
insert 22
insert 1
find 1
find 2
find 3
find 4
find 5
find 6
find 7
find 8
print
delete 3
delete 7
print
"""


def _mk(ops):
    return str(len(ops)) + "\n" + "\n".join(ops) + "\n"


EXAMPLES = [
    SAMPLE,
    _mk(["print"]),
    _mk(["find 5"]),
    _mk(["delete 3", "insert 3", "find 3", "print"]),
    _mk(["insert 10", "insert 5", "insert 15", "delete 10", "print", "find 10", "find 5"]),
    _mk(["insert 50", "insert 30", "insert 70", "insert 20", "insert 40", "insert 60",
         "insert 80", "insert 35", "insert 45", "delete 30", "print", "delete 20",
         "delete 70", "print", "find 35", "find 30"]),
    _mk(["insert -2000000000", "insert 2000000000", "insert 0", "find -2000000000",
         "find 2000000000", "delete 2000000000", "print", "delete 0", "print"]),
    _mk(["insert %d" % i for i in range(1, 61)] + ["print", "delete 30", "delete 60",
                                                   "find 30", "find 59", "print"]),
    _mk(["insert %d" % i for i in range(40, 0, -1)] + ["delete 20", "delete 40", "print",
                                                      "insert 40", "print", "find 1"]),
]


@st.composite
def inputs(draw):
    m = draw(st.integers(min_value=1, max_value=150))
    small = draw(st.booleans())
    if small:
        lo, hi = -20, 20
    else:
        lo, hi = -2000000000, 2000000000
    keys = st.integers(min_value=lo, max_value=hi)
    present = set()
    ops = []
    prints = 0
    inserts = 0
    for _ in range(m):
        choices = ["insert", "insert", "find", "delete"]
        if prints < 10:
            choices.append("print")
        c = draw(st.sampled_from(choices))
        if c == "insert" and inserts >= 100:
            c = "find"
        if c == "insert":
            k = draw(keys)
            if k in present:
                ops.append("find %d" % k)
            else:
                present.add(k)
                inserts += 1
                ops.append("insert %d" % k)
        elif c == "find":
            if present and draw(st.booleans()):
                k = draw(st.sampled_from(sorted(present)))
            else:
                k = draw(keys)
            ops.append("find %d" % k)
        elif c == "delete":
            if present and draw(st.integers(0, 4)) > 0:
                k = draw(st.sampled_from(sorted(present)))
            else:
                k = draw(keys)
            present.discard(k)
            ops.append("delete %d" % k)
        else:
            prints += 1
            ops.append("print")
    return _mk(ops)
