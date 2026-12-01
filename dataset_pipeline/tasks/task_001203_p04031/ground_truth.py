if __name__ == '__main__':
    N = intinput()
    As = list(map(int, input().split()))

    # total = (sum(As) + N - 1)//N
    # min_total = 0
    # for a in As:
    #     min_total += (a-total)*(a-total)
    min_total = 100010001
    for i in range(-100, 101):
        tmp = 0
        for a in As:
            tmp += (a-i)*(a-i)
        min_total = min(min_total, tmp)

    # 出力
    print(min_total)
