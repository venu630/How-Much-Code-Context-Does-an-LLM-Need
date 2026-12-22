        while True:
            try:
                val = B_[bi]
            except:
                break
            #print(bi, val, asum)
            if val == asum:
                bi2 = Bsum[bi][1]
                x1, y1 = A[ai]
                x2, y2 = B[bi2]
                time = (x2 - x1) * ope
                if time <= 0:
                    bi += 1
                    continue
                ans = min(ans, time*10)
            else:
                break
            bi += 1
