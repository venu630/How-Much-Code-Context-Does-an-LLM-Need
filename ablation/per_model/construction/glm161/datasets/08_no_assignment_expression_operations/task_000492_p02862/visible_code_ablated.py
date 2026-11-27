# coding: utf-8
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
#import numpy as np
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
week=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
def yn(b):
    if b:
        print("yes")
    else:
        print("no")
def Yn(b):
    if b:
        print("Yes")
    else:
        print("No")
def YN(b):
    if b:
        print("YES")
    else:
        print("NO")
class union_find():
    def __init__(self,n):
        
            
        
 
    def find(self,x):
        if(x!=self.P[x]):
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
        if self.rank[x]<self.rank[y]:
            
        elif self.rank[y]<self.rank[x]:
            
        else:
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def is_power(a,b):#aはbの累乗数か
    
    while now<a:
        
    if now==a:return True
    else:return False
def bin_(num,size):
    
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            
        else:
            
    return A
def facs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        if(mod>0):
    return A
def comb(n,r,mod,fac):
    if(n-r<0):return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def next_comb(num,size):
    
    
    
    
    
    
    if(num>=(1<<size)):return False
    else:
        return num
def get_primes(n,type="int"):
    
    
    
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                
    if(type=="bool"):return A
    
    for a in range(n+1):
        if(A[a]):B.append(a)
    return B
def is_prime(num):
    if(num<=2):return False
    
    while i*i<=num:
       if(num%i==0):return False
       
    return True
def ifelse(a,b,c):
    if a:return b
    else:return  c
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        if(a<n-1):
    return s
def factorize(n,type_="dict"):
      
      
    while b * b <= n:
        while n % b == 0:
              
            list_.append(b)
        
    if n > 1:list_.append(n)
    if type_=="dict":
        
        for a in list_:
            if a in dic:
                
            else:
                
        return dic
    elif type_=="list":
        return list_
    else:
        return None
def floor_(n,x=1):
    return x*(n//x)
def ceil_(n,x=1):
    return x*((n+x-1)//x)
#################################### ########
# coding: utf-8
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
#import numpy as np
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
def yn(b):
    if b:
        print("yes")
    else:
        print("no")
def Yn(b):
    if b:
        print("Yes")
    else:
        print("No")
def YN(b):
    if b:
        print("YES")
    else:
        print("NO")
class union_find():
    def __init__(self,n):
        
            
        
 
    def find(self,x):
        if(x!=self.P[x]):
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
        if self.rank[x]<self.rank[y]:
            
        elif self.rank[y]<self.rank[x]:
            
        else:
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def is_power(a,b):#aはbの累乗数か
    
    while now<a:
        
    if now==a:return True
    else:return False
def bin_(num,size):
    
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            
        else:
            
    return A
def facs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        if(mod>0):
    return A
def comb(n,r,mod,fac):
    if(n-r<0):return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def next_comb(num,size):
    
    
    
    
    
    
    if(num>=(1<<size)):return False
    else:
        return num
def get_primes(n,type="int"):
    
    
    
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                
    if(type=="bool"):return A
    
    for a in range(n+1):
        if(A[a]):B.append(a)
    return B
def is_prime(num):
    if(num<=2):return False
    
    while i*i<=num:
       if(num%i==0):return False
       
    return True
def ifelse(a,b,c):
    if a:return b
    else:return  c
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        if(a<n-1):
    return s
def factorize(n,type_="dict"):
      
      
    while b * b <= n:
        while n % b == 0:
              
            list_.append(b)
        
    if n > 1:list_.append(n)
    if type_=="dict":
        
        for a in list_:
            if a in dic:
                
            else:
                
        return dic
    elif type_=="list":
        return list_
    else:
        return None
def floor_(n,x=1):
    return x*(n//x)
def ceil_(n,x=1):
    return x*((n+x-1)//x)


main()