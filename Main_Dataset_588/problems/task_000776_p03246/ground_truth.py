    if not m1 == m2:
        ans = 0
        for i in range(N):
            if i % 2 == 0:
                if V[i] != m1:
                    ans += 1
            else:
                if V[i] != m2:
                    ans += 1
        print(ans)
        return
