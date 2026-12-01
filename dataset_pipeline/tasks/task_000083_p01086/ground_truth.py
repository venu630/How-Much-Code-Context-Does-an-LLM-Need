        for j in range(i, N):
            A = S[i:j+1] 
            C = [5, 12, 17, 24, 31]
            #print(sum(A))
            if sum(A) == 31:
                for k in A:
                    C = [x-k if x != 0 else x for x in C]
            if sum(C) == 0:
                ans = i
                flag = True
                break
