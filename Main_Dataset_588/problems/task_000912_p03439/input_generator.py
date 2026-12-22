from hypothesis import strategies as st

EXAMPLES = [
    "3\nMale\nFemale\nVacant\n",
    "3\nVacant\n",
    "5\nMale\nVacant\n",
    "3\nMale\nMale\nMale\nVacant\n",
    "7\nFemale\nMale\nFemale\nMale\nVacant\n",
    "99999\n" + "Male\n" * 20 + "Vacant\n",
    "99999\n" + "".join(("Male\n" if i % 2 == 0 else "Female\n") for i in range(20)) + "Vacant\n",
    "11\nMale\nMale\nFemale\nFemale\nMale\nFemale\nVacant\n",
    "12345\nFemale\nFemale\nFemale\nMale\nMale\nVacant\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.sampled_from([3, 5, 7, 9, 99997, 99999]),
        st.integers(min_value=1, max_value=49999).map(lambda x: 2 * x + 1),
    ))
    # number of non-vacant responses before Vacant; must be <= 20
    k = draw(st.one_of(
        st.integers(min_value=3, max_value=20),
        st.integers(min_value=3, max_value=20),
        st.integers(min_value=3, max_value=20),
        st.integers(min_value=0, max_value=2),
    ))
    resp = draw(st.lists(st.sampled_from(["Male", "Female"]), min_size=k, max_size=k))
    lines = [str(n)] + resp + ["Vacant"]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
