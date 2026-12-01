if __name__ == '__main__':
    N, K = mulinputs()
    *ds, = mulinputs()

    for n in range(N, 10000):
        nn = n
        is_ok = True
        while nn >= 1:
            num = nn % 10
            nn //= 10
            for dd in ds:
                if dd == num:
                    is_ok = False
                    break
            if not is_ok:
                break
        if is_ok:
            print(n)
            exit()
