#############<------------  Xorcestor_X ---------------->############

from math import *

# ... 




def precompute():
    global lpf
    lpf=[0]*1000001
    for i in range(2,1000001):
        if not lpf[i]:
            for j in range(i,1000001,i):
                if not lpf[j]:
                    lpf[j]=i




def binpow(a,b):
    res=1
    while b>0:
        if b&1:
            res*=a
        a*=a
        b>>=1
    return res




def modpow(a,b,x):
    res=1
    while b>0:
        if b&1:
            res*=a
            res%=x
        a*=a
        a%=x
        b>>=1
    return res

cont=[]

# ... 



 

def ternary_search(l,r):

    # ... 

    mino=f(l)
 

    # ... 

    return mino
 
x=int(input())
if 400<=x<=599:
    print(8)
[MASK]