    for i in range(len(xyuv)):
        if xyuv[0] == xyuv[i]:
            continue
        xyi,uvi = xyuv[i]

        t = get_cross_time(xy0 - xyi, uv0 - uvi)

        if t is None or t < 0:
            return False

        p0 = xy0 + uv0 * t
        for j in range(i + 1,len(xyuv)):
            xyj, uvj = xyuv[j]
            pj = xyj + uvj * t
            if is_zero(pj - p0):
                continue
            return False
        break
