if __name__ == '__main__':
    S = input()

    ret, i = '', 0
    while i < len(S):
        if S[i] == 'B':
            if i == 0:
                ret = ''
            else:
                ret = ret[:-2]
        else:
            ret += S[i]
        i += 1
    # 出力
    print(ret)
