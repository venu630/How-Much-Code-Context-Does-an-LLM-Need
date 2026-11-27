# coding=utf-8

###
### for atcorder program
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
#print("{0} {1} {2:.5f}".format(A//B, A%B, A/B))
#print("{0:.6f} {1:.6f}".format(R*R*math.pi,R*2*math.pi))
#print(" {}".format(i), end="")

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

while True:
    N = int(input())
    
    if N == 0:
        break
    
    S = []
    ans = None
    flag = False

    for i in range(N):
        S.append(len(input()))

    #print(S)

    for i in range(N):
        # Check if starting at word i, we can form a Short Phrase
        # We need to partition the words starting at i into 5 sections with letter counts 5,7,5,7,7
        # We'll use a pointer to track the current position in the list of word lengths
        ptr = i
        # The five required section lengths
        sections = [5, 7, 5, 7, 7]
        
        # Try to match each section in order
        for section_length in sections:
            current_sum = 0
            # Accumulate word lengths until we reach the section_length
            while ptr < N and current_sum < section_length:
                current_sum += S[ptr]
                ptr += 1
            
            # If we've exceeded the section length or reached the end of words prematurely,
            # this starting index 'i' is not valid.
            if current_sum != section_length:
                break
        
        # If we successfully matched all five sections, we found a valid Short Phrase.
        if ptr - i >= sum(sections): # This condition is effectively always true if the loop completes
            ans = i
            flag = True
        if flag:
            break

    print(ans+1)

