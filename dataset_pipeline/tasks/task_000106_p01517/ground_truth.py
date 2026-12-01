        for i in range(1, n):
            ai = a[i]
            if a[0][0] in ai[3:]:
                continue
            if ai[2] == '0':
                kr += int(ai[1])
                continue
            b.append([2**sn[ai[0]],int(ai[1]), sum(map(lambda x: 2**sn[x],ai[3:]))])
            bs[b[-1][0]] = b[-1][-1]
            bb[b[-1][0]] = b[-1][1]
