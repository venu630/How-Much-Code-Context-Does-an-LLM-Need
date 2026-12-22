    for a in range(1, 3501):
        for b in range(a, 3501):
            if (4 * a * b / n) - b - a == 0:
                continue
            c = round((a * b) / ((4 * a * b / n) - b - a))
            if c <= 0:
                continue
            if n * (a * b + b * c + c * a) == 4 * a * b * c:
                print(a,b,c)
                return
