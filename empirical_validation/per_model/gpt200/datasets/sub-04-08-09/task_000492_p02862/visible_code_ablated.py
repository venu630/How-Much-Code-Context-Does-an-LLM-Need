def main():
    input()
    [MASK]



import re
import math
import itertools
from copy import deepcopy
import random
from heapq import heappop,heappush
import time
import os
import queue
import sys
import datetime
from functools import lru_cache
readline=sys.stdin.readline
sys.setrecursionlimit(2000)
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
week=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
def yn(b):
        print("yes")
        print("no")
def Yn(b):
        print("Yes")
        print("No")
def YN(b):
        print("YES")
        print("NO")
class union_find():
    def __init__(self,n):
        
            
        
 
    def find(self,x):
        
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
            
            
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def is_power(a,b):
    
    while now<a:
        
    return True
    return False
def bin_(num,size):
    
    for a in range(size):
            
            
    return A
def facs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        
    return A
def comb(n,r,mod,fac):
    return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def next_comb(num,size):
    
    
    
    
    
    
    return False
        return num
def get_primes(n,type="int"):
    
    
    
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                
    return A
    
    for a in range(n+1):
        B.append(a)
    return B
def is_prime(num):
    return False
    
    while i*i<=num:
       return False
       
    return True
def ifelse(a,b,c):
    return b
    return  c
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        
    return s
def factorize(n,type_="dict"):
      
      
    while b * b <= n:
        while n % b == 0:
              
            list_.append(b)
        
    list_.append(n)
        
        for a in list_:
                
                
        return dic
        return list_
        return None
def floor_(n,x=1):
    return x*(n//x)
def ceil_(n,x=1):
    return x*((n+x-1)//x)
import re
import math
import itertools
from copy import deepcopy
import random
from heapq import heappop,heappush
import time
import os
import queue
import sys
import datetime
from functools import lru_cache
readline=sys.stdin.readline
sys.setrecursionlimit(2000)
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
def yn(b):
        print("yes")
        print("no")
def Yn(b):
        print("Yes")
        print("No")
def YN(b):
        print("YES")
        print("NO")
class union_find():
    def __init__(self,n):
        
            
        
 
    def find(self,x):
        
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
            
            
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def is_power(a,b):
    
    while now<a:
        
    return True
    return False
def bin_(num,size):
    
    for a in range(size):
            
            
    return A
def facs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        
    return A
def comb(n,r,mod,fac):
    return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def next_comb(num,size):
    
    
    
    
    
    
    return False
        return num
def get_primes(n,type="int"):
    
    
    
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                
    return A
    
    for a in range(n+1):
        B.append(a)
    return B
def is_prime(num):
    return False
    
    while i*i<=num:
       return False
       
    return True
def ifelse(a,b,c):
    return b
    return  c
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        
    return s
def factorize(n,type_="dict"):
      
      
    while b * b <= n:
        while n % b == 0:
              
            list_.append(b)
        
    list_.append(n)
        
        for a in list_:
                
                
        return dic
        return list_
        return None
def floor_(n,x=1):
    return x*(n//x)
def ceil_(n,x=1):
    return x*((n+x-1)//x)


main()