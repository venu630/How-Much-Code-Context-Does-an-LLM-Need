from hypothesis import strategies as st

EXAMPLES = [
    "36\n",
    "91\n",
    "314159265358979323846264338327950288419716939937551058209749445923078164062862089986280348253421170\n",
    "1\n",
    "9\n",
    "5555556\n",
    "4444449\n",
    "9999999999999999999999999999999999999999\n",
    "65454545454544449\n",
    "10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n",
    "5\n",
    "4396817\n",
]

ALPHABETS = ["0123456789", "456789", "45", "56", "0459", "49", "5", "4569", "0123", "789", "3456"]


@st.composite
def _num(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    alpha = draw(st.sampled_from(ALPHABETS))
    digits = draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n))
    if digits[0] == "0":
        digits[0] = draw(st.sampled_from("123456789"))
    return "".join(digits) + "\n"


@st.composite
def _mixed(draw):
    # concatenate segments from different alphabets
    k = draw(st.integers(min_value=1, max_value=8))
    s = ""
    for _ in range(k):
        alpha = draw(st.sampled_from(ALPHABETS))
        m = draw(st.integers(min_value=1, max_value=25))
        s += "".join(draw(st.lists(st.sampled_from(alpha), min_size=m, max_size=m)))
    if s[0] == "0":
        s = draw(st.sampled_from("123456789")) + s[1:]
    return s + "\n"


def inputs():
    return st.one_of(_num(), _mixed(), st.integers(min_value=1, max_value=10**6).map(lambda x: f"{x}\n"))
