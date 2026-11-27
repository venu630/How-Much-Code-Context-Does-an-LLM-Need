for add in ra(1, N + 1):
    if add * 2 >= N:
        break
    for i in ra(N):
        j = i + add
        k = j + add
        if k >= N:
            break
        # if S[i] == S[j] or S[j] == S[k] or S[k] == S[i]:
        if S[i] != S[j] and S[j] != S[k] and S[k] != S[i]:

            # print(i, j, k)
            # print(S[i], S[j], S[k])
            rem += 1
