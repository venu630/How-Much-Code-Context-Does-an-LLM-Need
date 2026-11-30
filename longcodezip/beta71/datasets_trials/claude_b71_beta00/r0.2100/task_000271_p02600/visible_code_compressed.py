#############<------------  Xorcestor_X ---------------->############

from math import *

# ... 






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

    return mino
 
x=int(input())
if 400<=x<=599:
    print(8)
[MASK]