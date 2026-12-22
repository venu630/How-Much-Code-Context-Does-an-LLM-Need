        elif s=="G":
            if r and b:
                A = sorted([i, r.pop(), b.pop()])
                bottom.add(A[0])
                top.add(A[2])
                mid.append(A[1])
            else:
                g.appendleft(i)
        elif s=="B":
            if r and g:
                A = sorted([i, r.pop(), g.pop()])
                bottom.add(A[0])
                top.add(A[2])
                mid.append(A[1])
            else:
                b.appendleft(i)
