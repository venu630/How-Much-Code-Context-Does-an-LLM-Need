    for i in range(N):
        a = P[i]
        b = P[(i + 1) % N]

        c_a = u.cross(a)
        c_b = u.cross(b)
        assert c_a != 0
        assert c_b != 0
        if c_a * c_b > 0:
            continue

        ba = b - a
        k = Fraction(a.cross(ba), u.cross(ba))
        if k == 0:
            return ON_EDGE
        if k < 0:
            neg_count += 1
