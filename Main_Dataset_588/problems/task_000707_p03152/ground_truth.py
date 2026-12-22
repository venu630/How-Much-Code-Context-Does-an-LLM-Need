    for i in range(1,N*M+1)[::-1]:
        if i in A_set and i in B_set:
            pass
        elif i in A_set:
            ans *= B_cnt
        elif i in B_set:
            ans *= A_cnt
        else:
            ans *= (B_cnt*A_cnt-(N*M-i))
        if A and i==A[-1]:
            A.pop()
            A_cnt+=1
        if B and i==B[-1]:
            B.pop()
            B_cnt+=1
