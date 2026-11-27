
import sys

def wantA(m):

      
      

    for i in Mi:

        while ind > 0 and Pl[ind-1] * i > m:
              

          

    return ret

def wantB(m):

      
      

      

    for i in Pl:

        while ind > 0 and Pl[ind-1] * i > m:
              

          

        if i ** 2 <= m:
              

        

      

      

    for i in Mi:

        while ind > 0 and Mi[ind-1] * i > m:
              

          

        if i ** 2 <= m:
              

        

    return ans
   


N,K = map(int,input().split())

A = list(map(int,input().split()))

Mi = []
znum = 0
Pl = []

for i in A:

    if i < 0:
        Mi.append(  )
    elif i == 0:
          
    else:
        Pl.append(i)

Mi.sort()
Pl.sort()

if len(Mi) * len(Pl) >= K:

    #小さい方からMi*Pl-K+1番目を求める
            

          
        

    [MASK]

    print (-1 * r)
    sys.exit()


K -= len(Mi) * len(Pl)

K -= znum * (len(Pl) + len(Mi) ) + znum * (znum-1) // 2

if K <= 0:
    print (0)
    sys.exit()



#小さい方からK番目を求める

l = 0
r = 10 ** 18 + 1

while r - l != 1:

          

      

    #print (m,num)

    if num >= K:
          
    else:
          

print (r)