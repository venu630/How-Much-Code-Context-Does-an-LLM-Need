for i in range(n):
    k = bb[i][2]
    if bkb[bb[i][0]][1] >= kkk[k][0] and kkk[k][1] >= bkb[bb[i][0]][0]:
        count += 0
    else:
        for j in range(kkk[k][1]-kkk[k][0]+1):
            if ppp[j+kkk[k][0]][0] >= bb[i][0] and ppppp[j+kkk[k][0]]:
                ppppp[i] = 0
                break
        else:
            count += 1
