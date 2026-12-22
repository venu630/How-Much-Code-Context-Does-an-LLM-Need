

import sys
import math

class mymath:
      

    def pnum_eratosthenes(self, n):
              
          

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                      
        return plist

    def pnum_check(self, n):
        if (n==1):
            return False
        elif (n==2):
            return True
        else:
            for x in range(2,n):
                if(n % x==0):
                    return False
            return True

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
    
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
            return False
        else:
            return float(n).is_integer()

    def dist(self, A, B):
          
        for i in range(len(A)):
                          
          
        return d

    def abs(self, n):
        if n >= 0:
            return n
        else:
            return -n   

mymath = mymath()

class output:
    def list(self, l):
          
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()






def printA(A):
      
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()




def get_input():
      
    while True:
        try:
            N.append(input())
        except EOFError:
            break
    return N

D = get_input()

for S in D:
      
      
    for s in S:
        if s == 'I':
              
        elif s == 'V':
            if temp == 'I':
                  
            else:
                  
        elif s == 'X':
            if temp == 'I':
                  
            else:
                  
        [MASK]
          
    print(ans)