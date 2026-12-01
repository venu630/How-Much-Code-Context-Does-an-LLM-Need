    for i in range(1, 10**10):
        i1 = i-1
        i2 = K-i-1
        if i1 >= len(A1):
            break
        if i2 >= len(A2) or i2 < 0:
            break

        #print(i1, i2)
        ans = min(A1[i1] + A2[i2] * 2, ans)
        ans = min(A1[i1] * 2 + A2[i2], ans)
