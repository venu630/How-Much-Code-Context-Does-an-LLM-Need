#############<------------  Xorcestor_X ---------------->############

from math import *

# ... 










def ternary_search(l,r):
    while r-l>10:
        m1=l+(r-l)/3
        m2=r-(r-l)/3
        f1=f(m1)
        f2=f(m2)
        if f1>f2:
            l=m1
        else:
            r=m2

    mino=f(l)

    for i in range(l,r+1):
        mino=min(mino,f(i))

    return mino

x=int(input())
if 400<=x<=599:
    print(8)
[MASK]