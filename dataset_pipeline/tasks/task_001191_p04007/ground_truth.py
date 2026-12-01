        for w in range(1,W-1):
            if h%2==0:
                T[h] += "#"
            elif A[h][w]=="#":
                T[h] += "#"
            else:
                T[h] += "."
            if h%2==1:
                S[h] += "#"
            elif A[h][w]=="#":
                S[h] += "#"
            else:
                S[h] += "."
