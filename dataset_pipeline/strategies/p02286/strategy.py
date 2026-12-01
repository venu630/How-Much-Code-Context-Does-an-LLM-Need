import hypothesis.strategies as st

MAXV = 2000000000

SAMPLE = """16
insert 35 99
insert 3 80
insert 1 53
insert 14 25
insert 80 76
insert 42 3
insert 86 47
insert 21 12
insert 7 10
insert 6 90
print
find 21
find 22
delete 35
delete 99
print
"""


def _mk(lines):
    return str(len(lines)) + "\n" + "\n".join(lines) + "\n"


def _chain():
    lines = ["insert %d %d" % (i, i) for i in range(50)]
    lines += ["print", "delete 49", "delete 0", "delete 25", "print", "find 25", "find 24"]
    return _mk(lines)


EXAMPLES = [
    SAMPLE,
    _mk(["print"]),
    _mk(["delete 5"]),
    _mk(["insert 5 10", "delete 5", "print", "find 5"]),
    _mk(["insert 10 100", "insert 5 50", "insert 15 60", "delete 10", "print"]),
    _mk(["insert 10 100", "insert 5 70", "insert 15 60", "insert 3 1", "insert 7 2",
         "delete 10", "print", "delete 5", "print", "delete 99", "print"]),
    _mk(["insert %d %d" % (MAXV, MAXV), "insert 0 0", "insert 1000000000 1999999999",
         "print", "delete %d" % MAXV, "find 0", "print", "delete 0", "delete 1000000000", "print"]),
    _chain(),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 150))
    small = draw(st.booleans())
    key_st = st.integers(0, 60) if small else st.integers(0, MAXV)
    pr_small = draw(st.booleans())
    pr_st = st.integers(0, 1000) if pr_small else st.integers(0, MAXV)
    present = []
    used_pr = set()
    inserts = 0
    lines = []
    for _ in range(n):
        t = draw(st.sampled_from(["insert", "insert", "insert", "delete", "delete", "delete", "find", "print"]))
        if t == "insert":
            if inserts >= 50:
                t = "delete"
            else:
                k = draw(key_st)
                if k in present:
                    t = "delete"
                else:
                    p = draw(pr_st)
                    tries = 0
                    while p in used_pr and tries < 5:
                        p = draw(pr_st)
                        tries += 1
                    if p in used_pr:
                        p = 0
                        while p in used_pr:
                            p += 1
                    used_pr.add(p)
                    present.append(k)
                    inserts += 1
                    lines.append("insert %d %d" % (k, p))
                    continue
        if t == "delete":
            if present and draw(st.integers(0, 4)) > 0:
                k = draw(st.sampled_from(present))
            else:
                k = draw(key_st)
            if k in present:
                present.remove(k)
            lines.append("delete %d" % k)
        elif t == "find":
            if present and draw(st.booleans()):
                k = draw(st.sampled_from(present))
            else:
                k = draw(key_st)
            lines.append("find %d" % k)
        elif t == "print":
            lines.append("print")
    if draw(st.booleans()):
        lines.append("print")
    return _mk(lines)


def inputs():
    return _gen()
