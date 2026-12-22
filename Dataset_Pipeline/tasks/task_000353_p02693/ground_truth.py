if __name__ == '__main__':
    N = intinput()
    A, B, = mulinputs()

    # 出力
    for i in range(A, B+1):
        if i % N == 0:
            print('OK')
            exit()
    print('NG')
