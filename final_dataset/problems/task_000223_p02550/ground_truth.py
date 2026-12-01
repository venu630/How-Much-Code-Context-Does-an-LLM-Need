if X not in seen:
    Out.int(ans)
else:
    stepsDiff = steps-seen[X][1]
    ansDiff = ans-stepsseen[seen[X][1]-1]

    remloops = N//stepsDiff
    N = N%stepsDiff

    ans += remloops*ansDiff

    while X != 0 and N>0:    
        ans += X
        X = (X**2)%M
        N-=1
    
    Out.int(ans)
