        if len(nq) == 0 or nq[-1] < A[i]:
            nq.append(A[i])
            num.append(1)
        elif nq[-1] == A[i]:
            num[-1] += 1

        else:

            while len(nq) >= 2 and nq[-2] >= A[i]:
                #print (num[-1] , (k ** (nq[-1] - nq[-2])))
                num[-2] += num[-1] // (k ** (nq[-1] - nq[-2]))
                nq.pop()
                num.pop()

            if nq[-1] == A[i]:
                num[-1] += 1
            else:
                nq[-1] = A[i]
                num[-1] = 2
