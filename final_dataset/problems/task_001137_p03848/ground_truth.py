    for k, v in cnt.items():
        if v == 1 and k != 0:
            print(0)
            return
        if k >= n:
            print(0)
            return
        if k == 0 and v != 1:
            print(0)
            return

        if k % 2 != parity:
            print(0)
            return
        if v != 1 and v != 2:
            print(0)
            return
