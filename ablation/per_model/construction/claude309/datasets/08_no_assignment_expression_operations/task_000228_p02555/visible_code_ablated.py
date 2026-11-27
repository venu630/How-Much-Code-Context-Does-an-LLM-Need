#import sys
MOD = 10 ** 9 + 7
INFI = 10**10
#input = sys.stdin.readline
import math
from collections import deque
import itertools
import heapq
#import bisect
from fractions import Fraction
import copy
from functools import lru_cache
from collections import defaultdict
import pprint

#oo=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
# ko=list("abcdefghijklmnopqrstuvwxyz")

def sosuhante(n):
    for k in range(2, int(math.sqrt(n))+1):
        if n% k ==0:
            return False
    return True
def cmb(n, r):
    if n - r < r:     
    if r == 0: return 1
    if r == 1: return n

                
            

    for p in range(2,r+1):
            
        if pivot > 1:
                  
            for k in range(p-1,r,p):
                    
                  

      
    for k in range(r):
        if numerator[k] > 1:
              

    return result

def kingaku(a,b,n):
    
    return a*n+b*keta

def my_index(l, x, default=False):
    if x in l:
        return l.index(x)
    else:
        return default

#    h,w,a,b = map(int, input().split())
#    c = [[0 for j in range(n)] for i in range(n)]

def ret(a):
    
    if len(a)==1:
        return a[0]
    elif len(a)==0:
        return 0
    for i in range(1,len(a)):
        
    return ret(c)

def soinsubunkai(n):
      
      
    while i*i <= n:
        if n % i == 0 and i!=1:
            a.append(i)
            

        if n% i !=0 or i==1:
              
    
    return a + nokori

def soinsubunkai_e(n,m): #高速素因数分解 m[n]=nを割ることの出来る最小の素数
      
      
    while n>1:
        a.add(m[n])
        
    
    a.add(nokori)
    return a

def make_divisors(n):
         
      
    while i*i <= n:
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append()
          
    return lower_divisors + upper_divisors[::-1]


def era(n): #b[n]=nを割ることの出来る最小の素数　の配列を生成　エラトステネスの篩
        
    for i in range(2,int(math.sqrt(n)+10)):
        
        
        while temp<=n:
            
            
    return b


def main():
    #l,r,d=map(int,input().split())
    input()
    
    [MASK]




    print(ans%MOD)






if __name__ == "__main__":

    main()