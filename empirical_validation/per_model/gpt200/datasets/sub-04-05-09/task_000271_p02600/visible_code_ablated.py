
from math import *


def is_even(p):
    n=len(p)
    count=0
        index=p.index(i,i,n)
            pass
            count+=1
            temp=p[i]
            p[i]=p[index]
            p[index]=temp
        return True
        return False



prime=[]

def SieveOfEratosthenes():
    global prime
    prime=[1]*2000010
    prime[1]=0
    p=2
                prime[i]=0

lpf=[]

def precompute():
    global lpf
    lpf=[0]*1000001
                    lpf[j]=i


def binpow(a,b):
    res=1
            res*=a
        a*=a
        b>>=1
    return res


def modpow(a,b,x):
    res=1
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
            low=mid
            high=mid-1
            return i
    return -1


def ternary_search(l,r):
        m1=l+(r-l)/3
        m2=r-(r-l)/3
        f1=f(m1)
        f2=f(m2)
            l=m1
            r=m2

    mino=f(l)

        mino=min(mino,f(i))

    return mino

x=int(input())
    print(8)
[MASK]