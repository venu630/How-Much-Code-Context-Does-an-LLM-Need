    for num in anums:
        x, y, b = num
        if b == 0:
            aaa.append(y)
            aaa.sort()
        else:
            id = bisect_left(aaa, y)
            if id != 0:
                ans += 1
                del aaa[id-1]
