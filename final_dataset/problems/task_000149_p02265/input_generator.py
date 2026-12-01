from hypothesis import strategies as st

EXAMPLES = [
    "7\ninsert 5\ninsert 2\ninsert 3\ninsert 1\ndelete 3\ninsert 6\ndelete 5\n",
    "9\ninsert 5\ninsert 2\ninsert 3\ninsert 1\ndelete 3\ninsert 6\ndelete 5\ndeleteFirst\ndeleteLast\n",
    "1\ninsert 0\n",
    "2\ninsert 1000000000\ndeleteFirst\n",
    "3\ninsert 7\ninsert 7\ndelete 7\n",
    "4\ninsert 1\ninsert 2\ndelete 9\ndeleteLast\n",
    "6\ninsert 3\ninsert 3\ninsert 4\ndelete 3\ndeleteLast\ndelete 4\n",
    "200\n" + "".join("insert %d\n" % (i % 5) for i in range(190))
    + "delete 0\ndelete 4\ndelete 3\ndeleteFirst\ndeleteLast\ndelete 1\ndelete 2\ndeleteFirst\ndeleteLast\ndelete 9\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    if small:
        key_st = st.integers(min_value=0, max_value=draw(st.integers(min_value=0, max_value=10)))
    else:
        key_st = st.one_of(
            st.integers(min_value=0, max_value=10**9),
            st.sampled_from([0, 1, 10**9, 10**9 - 1]),
        )
    del_weight = draw(st.integers(min_value=0, max_value=5))
    lst = []
    dels = 0
    lines = []
    for _ in range(k):
        can_del = len(lst) > 0 and dels < 20
        if can_del:
            r = draw(st.integers(min_value=0, max_value=9))
            do_del = r < del_weight
        else:
            do_del = False
        if not do_del:
            x = draw(key_st)
            lst.insert(0, x)
            lines.append("insert %d" % x)
        else:
            dels += 1
            t = draw(st.sampled_from(["delete", "delete", "deleteFirst", "deleteLast"]))
            if t == "deleteFirst":
                lst.pop(0)
                lines.append("deleteFirst")
            elif t == "deleteLast":
                lst.pop()
                lines.append("deleteLast")
            else:
                if draw(st.booleans()):
                    x = draw(st.sampled_from(lst))
                else:
                    x = draw(key_st)
                if x in lst:
                    lst.remove(x)
                lines.append("delete %d" % x)
    return str(len(lines)) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
