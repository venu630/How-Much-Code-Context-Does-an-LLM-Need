if __name__ == '__main__':
    A, B, H, M = mulinputs()
    if H == 0 and  M == 0:
            print(abs(A-B))
            exit()

    l = 1/(60*12)
    s = 1/60
    H = l * (H*60+M)
    M = s * M
    H *= 360
    M *= 360
    alpha = abs(H-M)
    alpha *=pi/180

    # 出力
    print(sqrt(A*A+B*B-2*A*B*cos(alpha)))
