    for x in range(1, N-2):
        a = ans[x]
        b = ans[x+1]
        if a == 0:
            print(0)
            return
        answer = answer * (a**b)
        count += b
        if count == N-1:
            break
