        if i == "R":
            if d == 0:
                k = 1
            d += 1
            d %= 4
            if d == 0 and k:ans += 1
        else:
            if d == 0:
                k = 0
            d -= 1
            d %= 4
