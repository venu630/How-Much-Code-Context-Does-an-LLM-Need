        if x <= 0:
            l[0] += x
            l[1] += y

            if y >= 0:
                tl[0] += x
                tl[1] += y
            if y <= 0:
                bl[0] += x
                bl[1] += y
