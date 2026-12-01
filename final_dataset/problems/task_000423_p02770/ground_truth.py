    for u in range(n//s):
        # print(u, l, r)
        num = bisect.bisect_left(comb, r) - bisect.bisect_left(comb, l)
        if r < l:
            num += s
        ret += num

        l -= b
        r -= b
        if l < 0:
            l += p
        if r < 0:
            r += p
