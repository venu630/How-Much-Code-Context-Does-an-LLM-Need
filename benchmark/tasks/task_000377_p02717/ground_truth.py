if __name__ == '__main__':
    X, Y, Z = mulinputs()

    tmp = X
    X = Y
    Y = tmp

    tmp = X
    X = Z
    Z = tmp

    print(X, Y, Z)
