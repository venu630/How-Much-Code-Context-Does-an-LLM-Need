        for a, b in zip(A, B):
            if a==b:
                continue
            flag = False
            for i in range(1, C + 1):
                if a%i==b or a%i>b*2:
                    cur = max(cur, i)
                    flag = True
                    break
            if not flag:
                print(-1)
                return
