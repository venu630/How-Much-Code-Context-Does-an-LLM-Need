"""
tenka1-2018 E
"""
input()
 input()   
    if slili[i][j] == '#':
        coinsetli[i+j+1].add(j-i)
    tmp=0
    tt= (i%2)-1
        if j in coinsetli[i]:
            tmp+=1
        coinacumdictli[i].append(tmp)
    tt= (i%2)-1
        coinacumdictli2[i].append(coinacumdictli[i][j]+coinacumdictli[i][j+1])
    tt= (i%2)-1
         
    coinlili[i]=sorted(list(map(rescale,coinsetli[i])))
[MASK]
    slili[i].reverse()
    if slili[i][j] == '#':
        coinsetli[i+j+1].add(j-i)
    tmp=0
    tt= (i%2)-1
        if j in coinsetli[i]:
            tmp+=1
        coinacumdictli[i].append(tmp)
    tt= (i%2)-1
        coinacumdictli2[i].append(coinacumdictli[i][j]+coinacumdictli[i][j+1])
    tt= (i%2)-1
         
    coinlili[i]=sorted(list(map(rescale,coinsetli[i])))
    tt= (i%2)-1
        j=2*(y-x)
        imj=i-j
        ipj=i+j
        if imj >= 1:
            ansdouble+=coinacumdictli2[imj][y]-coinacumdictli2[imj][x]
        if ipj <= h+w-1:
            ansdouble+=coinacumdictli2[ipj][y]-coinacumdictli2[ipj][x]
print(ansdouble//2)