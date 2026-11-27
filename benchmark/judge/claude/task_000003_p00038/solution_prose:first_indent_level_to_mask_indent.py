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
    
    ### intチェック
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
            return False
        else:
            return float(n).is_integer()

    ### 幾何学問題用
    def dist(self, A, B):
        d = 0
        for i in range(len(A)):
            d += (A[i]-B[i])**2            
        d = d**(1/2)
        return d

    ### 絶対値
    def abs(self, n):
        if n >= 0:
            return n
        else:
            return -n   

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

# ソート（代入する必要なし）
# N.sort()

# 10000個の素数リスト
# P = mymath.pnum_eratosthenes(105000)

def get_input():
    N = []
    while True:
        try:
            #N.append(input())
            #N.append(int(input()))
            #N.append(float(input()))
            #N.append([int(x) for x in input().split()])
            N.append([int(x) for x in input().split(',')])
        except EOFError:
            break
    return N

### 0038

D = get_input()

for d in D:
    ans = "null"
    
    L = [0 for x in range(13)]
    for i in d:
        L[i-1] += 1

    pairs = sum(1 for x in L if x == 2)
    threes = sum(1 for x in L if x == 3)
    fours = sum(1 for x in L if x == 4)
    
    # Check straight
    is_straight = False
    # Normal straight: 5 consecutive values
    # Cards are at indices 0-12 (values 1-13)
    # For straight check, treat A(index 0) as both low and high
    
    # Create extended list: A 2 3 4 5 6 7 8 9 10 J Q K A
    # indices 0..12, with A at both ends
    extended = L[1:] + [L[0]]  # 2,3,4,5,6,7,8,9,10,J,Q,K,A (indices 0-12)
    # Original L: A=0, 2=1, 3=2, 4=3, 5=4, 6=5, 7=6, 8=7, 9=8, 10=9, J=10, Q=11, K=12
    
    # Check 5 consecutive in L (treating as circular for A)
    # Straight possibilities:
    # A 2 3 4 5: L[0],L[1],L[2],L[3],L[4]
    # 2 3 4 5 6: L[1],L[2],L[3],L[4],L[5]
    # ...
    # 9 10 J Q K: L[8],L[9],L[10],L[11],L[12]
    # 10 J Q K A: L[9],L[10],L[11],L[12],L[0]
    
    # Check A-2-3-4-5
    if L[0]==1 and L[1]==1 and L[2]==1 and L[3]==1 and L[4]==1:
        is_straight = True
    # Check 10-J-Q-K-A
    if L[9]==1 and L[10]==1 and L[11]==1 and L[12]==1 and L[0]==1:
        is_straight = True
    # Check 2-3-4-5-6 through 9-10-J-Q-K
    for start in range(1, 9):
        if all(L[start+i]==1 for i in range(5)):
            is_straight = True
    
    if fours == 1:
        ans = "four card"
    elif threes == 1 and pairs == 1:
        ans = "full house"
    elif is_straight:
        ans = "straight"
    elif threes == 1:
        ans = "three card"
    elif pairs == 2:
        ans = "two pair"
    elif pairs == 1:
        ans = "one pair"
    else:
        ans = "null"
    
    print(ans)
