            for j in range(M,-1,-1):#上位桁から見て
                p=1<<j
                if p<=T2:
                    T2-=p
                    m=p
                    cnt+=1
                    if a+p<=A[0]:
                        a+=p# 可能なら足していく
                    else:
                        b+=p
