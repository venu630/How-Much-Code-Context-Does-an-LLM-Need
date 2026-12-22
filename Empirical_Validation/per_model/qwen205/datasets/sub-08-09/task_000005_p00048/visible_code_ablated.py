

import sys
import math

class mymath:
      

    def pnum_eratosthenes(self, n):
              
          

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                      
        return plist

    def gcd(self, a, b):
        if b == 0:
            return a
        return self.gcd(b, a%b)

    def lcm(self, a, b):
        return (a*b)//self.gcd(a,b)

    def mul(self, A, B):
          
        for a in A:
              
            for j, row in enumerate(a):
                  
            ans.append(c)
        return ans

mymath = mymath()

class output:
    def list(self, l):
          
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()






def get_input():
      
    while True:
        try:
            N.append(float(input()))
        except EOFError:
            break
    return N

N = get_input()

for i in N:
    if i <= 48.00 :
        print("light fly")
    elif 48.00 < i <= 51.00:
        print("fly")
    elif 51.00 < i <= 54.00:
        print("bantam")
    [MASK]