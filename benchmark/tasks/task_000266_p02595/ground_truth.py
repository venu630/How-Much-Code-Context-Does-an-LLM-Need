if __name__ == '__main__':
    N, D = mulinputs()
    cnt = 0
    for _ in range(N):
        x, y = mulinputs()
        if dist(x,y) <= D:
            cnt += 1

    # 出力
    print(cnt)
