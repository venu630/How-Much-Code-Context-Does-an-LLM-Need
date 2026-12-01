for i in range(N):
    c = C[N-1-i]
    bx = AB.get(2*N-2*i)
    AB.add(bx, -1)
    if c < bx:
        break
    bn = c - bx
    k = AB.leq(bn)
    if k == 0:
        break
    a = AB.get(k)
    b = bx
    AB.add(a, -1)
    Ans.append((a, b, c))
else:
    print('\n'.join('{} {} {}'.format(*a) for a in Ans))
    ans = 1
