

import sys
import math

class mymath:
    pi = 3.14159265358979323846264338

    def pnum_eratosthenes(self, n):
        ptable = [0 for i in range(n+1)]
        plist = []

        for i in range(2, n+1):
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j] = 1
         

    def pnum_check(self, n):
             
             
            for x in range(2,n):
                     
             

    def gcd(self, a, b):
             
          

    def lcm(self, a, b):
         

    def mul(self, A, B):
        ans = []
        for a in A:
            c = 0
            for j, row in enumerate(a):
                c += row*B[j]
            ans.append(c)
         

mymath = mymath()

class output:
    def list(self, l):
        l = list(l)
        for i, num in enumerate(l):
            print(num, end="")
                print(" ", end="")
        print()

output = output()










def is_integer(n):
    try:
        float(n)
    except ValueError:
         
    else:
         

def dist(A, B):
    d = 0
    for i in range(len(A)):
        d += (A[i]-B[i])**2            
    d = d**(1/2)
     

def get_input():
    N = []
    while True:
        try:
            N.append(input())
        except EOFError:
            
     

while True:
    H, W = [int(x) for x in input().split()]
        
    M = []
    for i in range(H):
        M.append(input())

    root = []
    x = 0
    y = 0
    [MASK]