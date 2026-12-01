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

def calc_cost(amount, shop):
    bag_size, unit_price, discount_threshold, discount_rate = shop
    bags_needed = math.ceil(amount / bag_size)
    
    full_discount_groups = bags_needed // discount_threshold
    remaining_bags = bags_needed % discount_threshold
    
    discounted_bags = full_discount_groups * discount_threshold
    total_cost = (discounted_bags * unit_price * (1 - discount_rate)) + (remaining_bags * unit_price)
    return int(total_cost)

def solve():
    datasets = []
    while True:
        line = input().strip()
        if line == '0':
            break
        datasets.append(int(line))
    
    # Shop info: (bag_size, unit_price, discount_threshold, discount_rate)
    shops = [
        (200, 380, 5, 0.20),  # Shop A
        (300, 550, 4, 0.15),  # Shop B
        (500, 850, 3, 0.12)   # Shop C
    ]
    
    for amount in datasets:
        min_cost = float('inf')
        
        # Try all combinations of shops
        # Since amount is at most 5000g and divisible by 100, we can try reasonable bag counts
        # For each shop, calculate max bags needed: 5000/200=25, 5000/300≈17, 5000/500=10
        # We'll try combinations where total amount >= required amount
        
        # Try all possible bag counts for each shop
        for a_bags in range(0, 26):  # Shop A: up to 25 bags (5000g)
            for b_bags in range(0, 18):  # Shop B: up to 17 bags (5100g)
                for c_bags in range(0, 11):  # Shop C: up to 10 bags (5000g)
                    total_amount = a_bags * 200 + b_bags * 300 + c_bags * 500
                    if total_amount >= amount:
                        # Calculate cost for each shop separately
                        cost_a = calc_cost(a_bags * 200, shops[0]) if a_bags > 0 else 0
                        cost_b = calc_cost(b_bags * 300, shops[1]) if b_bags > 0 else 0
                        cost_c = calc_cost(c_bags * 500, shops[2]) if c_bags > 0 else 0
                        total_cost = cost_a + cost_b + cost_c
                        min_cost = min(min_cost, total_cost)
        
        print(min_cost)

solve()


