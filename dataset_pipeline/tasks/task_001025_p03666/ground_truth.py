if n%2 == 1:
    for u,l in cand:
        if l <= b <= u:
            flag = True
            break
else:
    for l,u in cand:
        if range_and((l, u), (b-d, b-c)):
            flag = True
        if range_and((l, u), (b+c, b+d)):
            flag = True
