    if A == B:
        flg = (A == 5) and (C == 7)
        print(yn[not flg::2])
    elif B == C:
        flg = (B == 5) and (A == 7)
        print(yn[not flg::2])
    elif C == A:
        flg = (C == 5) and (B == 7)
        print(yn[not flg::2])
    else:
        print('NO')
