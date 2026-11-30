# coding=utf-8

###
### for atcorder program
###

import sys
import math
import array

# math class

# ... 



    def gcd(self, a, b):
        if b == 0:
            return a
        return self.gcd(b, a%b)

    ### LCM


    def lcm(self, a, b):
        return (a*b)//self.gcd(a,b)

    ### Mat Multiplication


    def mul(self, A, B):
        ans = []
        for a in A:
            c = 0
            for j, row in enumerate(a):
                c += row*B[j]
            ans.append(c)
        return ans

mymath = mymath()

### output class

# ... 


    def list(self, l):

    # ... 

#i = input()
#N = int(input())
#A, B, C = [x for x in input().split()]
#N, K = [int(x) for x in input().split()]
#inlist = [int(w) for w in input().split()]
#R = float(input())
#A = [int(x) for x in input().split()]
#for line in sys.stdin.readlines():
#    x, y = [int(temp) for temp in line.split()]
 

### output sample
#print("{0} {1} {2:.5f}".format(A//B, A%B, A/B))
#print("{0:.6f} {1:.6f}".format(R*R*math.pi,R*2*math.pi))
#print(" {}".format(i), end="")



def main():
    ans = []
    [MASK]
        
    for i in ans:
        print(i)

if __name__ == '__main__':
    main()