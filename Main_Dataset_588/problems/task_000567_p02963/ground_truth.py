    while x1 > xymax:
        if y2 >= xymax or prime.is_prime(x1):
            break
        tmp = prime.find_factor(x1)
        y2 *= tmp
        x1 //= tmp
    else:
        while x2 > xymax or (x1 == x2 and y1 == y2):
            if y1 >= xymax or prime.is_prime(x2):
                break
            tmp = prime.find_factor(x2)
            y1 *= tmp
            x2 //= tmp
        else:
            print(0, 0, x1, y1, x2, y2)
            break
