

import sys
import math
import array

class mymath:
    pi = 3.14159265358979323846264338

    def pnum_eratosthenes(self, n):
        ptable = [0 for i in range(n+1)]
        plist = []

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j] = 1
        return plist

    def gcd(self, a, b):
        if b == 0:
            return a
        return self.gcd(b, a%b)

    def lcm(self, a, b):
        return (a*b)//self.gcd(a,b)

    def mul(self, A, B):
        ans = []
        for a in A:
            c = 0
            for j, row in enumerate(a):
                c += row*B[j]
            ans.append(c)
        return ans

mymath = mymath()

class output:
    def list(self, l):
        l = list(l)
        print(" ", end="")
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()



def main():
    A = []

    while(True):
        m, f, r = [int(x) for x in input().split()]
        if (m == -1) and (f == -1) and (r == -1):
            break
        else:
            A.append([m,f,r])
    
    for i in A:
        seiseki = i[0]+i[1]
        if i[0]==-1 or i[1]==-1:
            print("F")
        [MASK]

if __name__ == '__main__':
    main()