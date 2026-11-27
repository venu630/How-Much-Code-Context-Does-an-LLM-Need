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

def calc_cost(bags, unit_price, discount_unit, discount_rate):
    discounted_bags = (bags // discount_unit) * discount_unit
    normal_bags = bags % discount_unit
    cost = unit_price * discounted_bags * (1 - discount_rate) + unit_price * normal_bags
    return cost

def solve(a):
    min_cost = float('inf')
    
    # Shop A: 200g per bag, 380 yen, discount per 5 bags, 20% off
    # Shop B: 300g per bag, 550 yen, discount per 4 bags, 15% off
    # Shop C: 500g per bag, 850 yen, discount per 3 bags, 12% off
    
    # Try all combinations of bags from A, B, C
    # Max bags needed: a / 200 for A, a / 300 for B, a / 500 for C
    max_a = a // 200 + 1
    max_b = a // 300 + 1
    max_c = a // 500 + 1
    
    for na in range(max_a + 1):
        for nb in range(max_b + 1):
            for nc in range(max_c + 1):
                total_g = na * 200 + nb * 300 + nc * 500
                if total_g == a:
                    cost_a = calc_cost(na, 380, 5, 0.20)
                    cost_b = calc_cost(nb, 550, 4, 0.15)
                    cost_c = calc_cost(nc, 850, 3, 0.12)
                    total_cost = cost_a + cost_b + cost_c
                    if total_cost < min_cost:
                        min_cost = total_cost
    
    return int(min_cost)

N = get_input()
for line in N:
    a = int(line)
    if a == 0:
        break
    print(solve(a))


