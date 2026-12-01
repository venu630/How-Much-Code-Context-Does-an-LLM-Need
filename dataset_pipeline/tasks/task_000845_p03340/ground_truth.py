    for l in range(n):
        f = False
        cumulativebitl = cumulativebit[l]
        al = a[l]
        for r in range(r, n):
            cumulativebitr = cumulativebit[r]
            ar = a[r]
            for bi in range(bitlength):
                if cumulativebitr[bi] - cumulativebitl[bi] >= 2 or (l != r and len(ar) > bi and len(al) > bi and int(ar[bi]) and int(al[bi])):
                    f = True
                    break
            if f:
                break
        if f:
            ans += r - l
        else:
            ans += r - l + 1
