#############<------------  Xorcestor_X ---------------->############

from math import *


def is_even(p):
    n=len(p)
    count=0
        index=p.index(i,i,n)
        if i==index:
            pass
        else:
            count+=1
            temp=p[i]
            p[i]=p[index]
            p[index]=temp
    # print(p)
    if count%2==0:
        return True
    else:
        return False



prime=[]

def SieveOfEratosthenes():
    global prime
    prime=[1]*2000010
    prime[1]=0
    p=2
        if prime[p]:
                prime[i]=0

lpf=[]

def precompute():
    global lpf
    lpf=[0]*1000001
        if not lpf[i]:
                if not lpf[j]:
                    lpf[j]=i


def binpow(a,b):
    res=1
        if b&1:
            res*=a
        a*=a
        b>>=1
    return res


def modpow(a,b,x):
    res=1
        if b&1:
            res*=a
            res%=x
        a*=a
        a%=x
        b>>=1
    return res

cont=[]

def f(x):
    global cont
    total=0
        total+=abs(i-x)
    return total


def bs(low,high,target):
        mid=(low+high)/2
        if arr[mid]<target:
            low=mid
        else:
            high=mid-1
        if arr[o]<target:
            return i
    return -1


def ternary_search(l,r):
        m1=l+(r-l)/3
        m2=r-(r-l)/3
        f1=f(m1)
        f2=f(m2)
        if f1>f2:
            l=m1
        else:
            r=m2

    mino=f(l)

        mino=min(mino,f(i))

    return mino

x=int(input())
if 400<=x<=599:
    print(8)
[MASK]