if __name__ == '__main__':
    N = intinput()
    K = intinput()
    X = intinput()
    Y = intinput()

    if N <= K:
        print(X*N)
    else:
        print(X*K + Y*(N-K))
