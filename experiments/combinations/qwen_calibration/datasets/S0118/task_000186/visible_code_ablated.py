
import sys


    ind = len(Pl)
    ret = 0


            ind -= 1

        ret += ind

     


    ans = 0
    ret = 0

    ind = len(Pl)


            ind -= 1

        ret += ind

        if i ** 2 <= m:
            ret -= 1

    ans += ret // 2

    ret = 0

    ind = len(Mi)


            ind -= 1

        ret += ind

        if i ** 2 <= m:
            ret -= 1

    ans += ret // 2

     
   


  

  



    if i < 0:
        Mi.append(-1 * i)
    elif i == 0:
        znum += 1
    else:
        Pl.append(i)

Mi.sort()
Pl.sort()

if len(Mi) * len(Pl) >= K:

    #小さい方からMi*Pl-K+1番目を求める
    K = len(Mi) * len(Pl) - K + 1

    l = Mi[0] * Pl[0] - 1
    r = Mi[-1] * Pl[-1]

    [MASK]

    
    sys.exit()




if K <= 0:
    
    sys.exit()



#小さい方からK番目を求める



    m = (r + l) // 2

    num = wantB(m)

    #print (m,num)

    if num >= K:
        r = m
    else:
        l = m

