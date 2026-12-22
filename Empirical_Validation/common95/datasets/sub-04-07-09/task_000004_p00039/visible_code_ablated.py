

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
         
    
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
             
        else:
             

    def dist(self, A, B):
        d = 0
        for i in range(len(A)):
            d += (A[i]-B[i])**2            
        d = d**(1/2)
         

    def abs(self, n):
             
                

mymath = mymath()

class output:
    def list(self, l):
        l = list(l)
        for i, num in enumerate(l):
            print(num, end="")
                print(" ", end="")
        print()

output = output()






def printA(A):
    N = len(A)
    for i, n in enumerate(A):
        print(n, end='')
            print(' ', end='')
    print()




def get_input():
    N = []
    while True:
        try:
            N.append(input())
        except EOFError:
            
     

D = get_input()

for S in D:
    ans = 0
    temp = ''
    for s in S:
            ans += 1
                ans += 3
                ans += 5
                ans += 8
                ans += 10
        [MASK]
        temp = s
    print(ans)