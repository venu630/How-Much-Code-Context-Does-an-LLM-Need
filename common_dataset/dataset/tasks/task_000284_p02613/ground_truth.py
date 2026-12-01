    for i in range(n):
        s = insr()
        if s == "AC":
            q = q + 1
        elif s == "WA":
            w = w + 1
        elif s == "TLE":
            qq = qq + 1
        else:
            ww = ww + 1
