# coding=utf-8

###
### for python program
###

import sys
import math

# math class
class mymath:
    ### pi
    pi = 3.14159265358979323846264338

    ### Prime Number
    def pnum_eratosthenes(self, n):
        ptable = [0 for i in range(n+1)]
        plist = []

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j] = 1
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

    ### GCD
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
class output:
    ### list
    def list(self, l):
        l = list(l)
        #print(" ", end="")
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()

### input sample
#i = input()
#N = int(input())
#A, B, C = [x for x in input().split()]
#N, K = [int(x) for x in input().split()]
#inlist = [int(w) for w in input().split()]

#R = float(input())
#A.append(list(map(int,input().split())))

#for line in sys.stdin.readlines():
#    x, y = [int(temp) for temp in line.split()]

#abc list
#abc = [chr(ord('a') + i) for i in range(26)]

### output sample
# print("{0} {1} {2:.5f}".format(A//B, A%B, A/B))
# print("{0:.6f} {1:.6f}".format(R*R*math.pi,R*2*math.pi))
# print(" {}".format(i), end="")

def printA(A):
    N = len(A)
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()

# リスト内包表記 ifあり
# [x-k if x != 0 else x for x in C]

# ソート
# N = N.sort()

# 10000個の素数リスト
# P = mymath.pnum_eratosthenes(105000)

def is_integer(n):
    try:
        float(n)
    except ValueError:
        return False
    else:
        return float(n).is_integer()

def dist(A, B):
    d = 0
    for i in range(len(A)):
        d += (A[i]-B[i])**2            
    d = d**(1/2)
    return d

def get_input():
    N = []
    while True:
        try:
            N.append(input())
            #N.append(int(input()))
            #N.append(float(input()))
        except EOFError:
            break
    return N

def solve():
    while True:
        a = int(input().strip())
        if a == 0:
            break
        
        min_cost = float('inf')
        
        # Iterate through possible numbers of bags from shop C (500g)
        # The maximum number of C bags is a // 500
        max_c = a // 500
        for c in range(max_c + 1):
            remaining_after_c = a - c * 500
            if remaining_after_c < 0:
                continue
            
            # Iterate through possible numbers of bags from shop B (300g)
            # The maximum number of B bags is remaining_after_c // 300
            max_b = remaining_after_c // 300
            for b in range(max_b + 1):
                remaining_after_b = remaining_after_c - b * 300
                if remaining_after_b < 0:
                    continue
                
                # The remaining amount must be bought from shop A (200g)
                if remaining_after_b % 200 == 0:
                    a_count = remaining_after_b // 200
                    
                    # Calculate total cost for this combination (a_count, b, c)
                    # Shop A: 5 bags discount
                    a_discounted_sets = a_count // 5
                    a_remaining_bags = a_count % 5
                    cost_a = (a_discounted_sets * 5 * 380 * 0.8) + (a_remaining_bags * 380)
                    
                    # Shop B: 4 bags discount
                    b_discounted_sets = b // 4
                    b_remaining_bags = b % 4
                    cost_b = (b_discounted_sets * 4 * 550 * 0.85) + (b_remaining_bags * 550)
                    
                    # Shop C: 3 bags discount
                    c_discounted_sets = c // 3
                    c_remaining_bags = c % 3
                    cost_c = (c_discounted_sets * 3 * 850 * 0.88) + (c_remaining_bags * 850)
                    
                    total_cost = cost_a + cost_b + cost_c
                    
                    if total_cost < min_cost:
                        min_cost = total_cost
        
        # The problem requires an integer output, so we round the result.
        # Since the calculations are based on integer inputs and discount rates
        # that result in integer costs (e.g., 380*5*0.8 = 1520), the total_cost
        # should always be an integer. Rounding is a safe way to ensure this.
        print(int(round(min_cost)))

solve()


