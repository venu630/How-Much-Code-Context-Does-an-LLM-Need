
import sys

def wantA(m):

    ind = len(Pl)
    ret = 0

    for i in Mi:

        while ind > 0 and Pl[ind-1] * i > m:
            ind -= 1

        ret += ind

    return ret

def wantB(m):

    ans = 0
    ret = 0

    ind = len(Pl)

    for i in Pl:

        while ind > 0 and Pl[ind-1] * i > m:
            ind -= 1

        ret += ind

            ret -= 1

    ans += ret // 2

    ret = 0

    ind = len(Mi)

    for i in Mi:

        while ind > 0 and Mi[ind-1] * i > m:
            ind -= 1

        ret += ind

            ret -= 1

    ans += ret // 2

    return ans
   


  input()

  input()


for i in A:

        Mi.append(-1 * i)
        znum += 1
        Pl.append(i)

Mi.sort()
Pl.sort()


    K = len(Mi) * len(Pl) - K + 1

    l = Mi[0] * Pl[0] - 1
    r = Mi[-1] * Pl[-1]

    [MASK]

    print (-1 * r)
    sys.exit()




    print (0)
    sys.exit()





while r - l != 1:

    m = (r + l) // 2

    num = wantB(m)


        r = m
        l = m

print (r)