    while True:
        mn = 1e20
        for i in range(start, end + 1):
            res = T(i)
            if res < mn:
                mn = res
                idx = i
        print("start, end, mn, idx = {}, {}, {}, {}".format(start, end, mn, idx))
        start *= 10
        end = end * 10 + 9
