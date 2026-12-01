if __name__ == '__main__':
    N = intinput()
    indatas = list(mulinputs())

    i = 0
    diffs = [0]
    l, r = 0, 1
    total = 0
    while r < N:
        while r < N and indatas[r] < indatas[l]:
            total += indatas[l] - indatas[r]
            r += 1
        l = r
        r += 1
    # 出力
    print(total)
