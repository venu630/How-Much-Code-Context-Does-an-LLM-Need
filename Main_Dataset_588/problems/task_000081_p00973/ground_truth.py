    for i in range(1, N - 1):
        a = Points[i] - Points[0]
        b = Points[i + 1] - Points[i]
        area_4 = a.cross(b) * 2
        if total_area_4 + area_4 <= total_area_2:
            total_area_4 += area_4
            continue
        rest = total_area_2 - total_area_4
        k = Fraction(total_area_2 - total_area_4, area_4)
        assert 0 <= k < 1

        bi = i
        bk = k
        bv = Points[i] + k * (Points[i + 1] - Points[i])
        dprint('bi =', bi, 'bk =', bk, 'bv =', bv)
        break
