if __name__ == '__main__':
    N = intinput()
    datas = list(mulinputs())
    bucket = [0] * N
    for data in datas:
        bucket[data-1] += 1

    # 出力
    for b in bucket:
        print(b)
