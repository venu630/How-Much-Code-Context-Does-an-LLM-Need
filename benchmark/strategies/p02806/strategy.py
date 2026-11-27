# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "3\ndwango 2\nsixth 5\nprelims 25\ndwango\n",
    "1\nabcde 1000\nabcde\n",
    "15\nypnxn 279\nkgjgwx 464\nqquhuwq 327\nrxing 549\npmuduhznoaqu 832\ndagktgdarveusju 595\nwunfagppcoi 200\ndhavrncwfw 720\njpcmigg 658\nwrczqxycivdqn 639\nmcmkkbnjfeod 992\nhtqvkgkbhtytsz 130\ntwflegsjz 467\ndswxxrxuzzfhkp 989\nszfwtzfpnscgue 958\npmuduhznoaqu\n",
    "1\n" + "z" * 100 + " 1\n" + "z" * 100 + "\n",
    "50\n" + "".join("s%s 1000\n" % ("a" * (i + 1)) for i in range(50)) + "sa\n",
    "50\n" + "".join("s%s 1000\n" % ("a" * (i + 1)) for i in range(50)) + "s" + "a" * 50 + "\n",
    "2\na 1\nb 1\nb\n",
    "2\na 1\nb 1\na\n",
    "4\nx 7\ny 1000\nz 3\nw 1\ny\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 50))
    names = draw(st.lists(
        st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=100),
        min_size=n, max_size=n, unique=True))
    ts = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        idx = 0
    elif mode == 1:
        idx = n - 1
    else:
        idx = draw(st.integers(0, n - 1))
    lines = [str(n)] + ["%s %d" % (names[i], ts[i]) for i in range(n)] + [names[idx]]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
