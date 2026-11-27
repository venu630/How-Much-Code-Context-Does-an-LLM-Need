

import sys
import math

    pi = 3.14159265358979323846264338

        ptable = [0 for i in range(n+1)]
        plist = []

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j] = 1
        return plist

        if (n==1):
            return False
        elif (n==2):
            return True
        else:
            for x in range(2,n):
                if(n % x==0):
                    return False
            return True

        if b == 0:
            return a
        return self.gcd(b, a%b)

        return (a*b)//self.gcd(a,b)

        ans = []
        for a in A:
            c = 0
            for j, row in enumerate(a):
                c += row*B[j]
            ans.append(c)
        return ans
    
        try:
            float(n)
        except ValueError:
            return False
        else:
            return float(n).is_integer()

        d = 0
        for i in range(len(A)):
            d += (A[i]-B[i])**2            
        d = d**(1/2)
        return d

        if n >= 0:
            return n
        else:
            return -n   

mymath = mymath()

        l = list(l)
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()






    N = len(A)
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()




    N = []
    while True:
        try:
            N.append(input())
        except EOFError:
            break
    return N

D = get_input()

for S in D:
    ans = 0
    temp = ''
    for s in S:
        if s == 'I':
            ans += 1
        elif s == 'V':
            if temp == 'I':
                ans += 3
            else:
                ans += 5
        elif s == 'X':
            if temp == 'I':
                ans += 8
            else:
                ans += 10
        [MASK]
        temp = s
    print(ans)