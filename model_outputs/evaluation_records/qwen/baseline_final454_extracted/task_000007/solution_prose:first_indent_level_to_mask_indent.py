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

def main():
    # Read the coordinate triple
    coord_line = input().split()
    while coord_line != ['0', '0', '0']:
        # Convert coordinate triple to integers
        coord = tuple(map(int, coord_line))
        
        # Process each integer until we hit the termination line
        while True:
            try:
                line = input().strip()
                if line == '':
                    continue
                num = int(line)
                
                # Check if it's the termination line
                if num == 0 and coord == (0, 0, 0):
                    break
                    
                # Check if the number is prime
                if mymath.pnum_check(num):
                    # Calculate Euclidean distance between num and coord
                    # Treat num as a 1D point [num] and coord as a 3D point
                    # But the problem says "coordinate triple", so we need to handle this properly
                    # Since num is a single integer, we'll consider it as a 1D point
                    # and coord as a 3D point, but distance calculation needs same dimensions
                    # Looking at the problem again: "distance between the integer and the coordinate triple"
                    # This likely means treating the integer as a point in 3D space where all coordinates are the integer
                    # Or more plausibly, the integer is a 1D point and we need to extend coord to 1D
                    # But the most reasonable interpretation is that the integer is compared to each coordinate
                    # Actually, re-reading: "Euclidean distance between the integer and the coordinate triple"
                    # This suggests the integer is treated as a point in 3D space: (num, num, num)
                    # Then distance = sqrt((num-coord[0])**2 + (num-coord[1])**2 + (num-coord[2])**2)
                    
                    # Calculate distance
                    d_squared = sum((num - coord[i])**2 for i in range(3))
                    d = d_squared ** 0.5
                    
                    # Check if distance is integer
                    if d.is_integer():
                        print('OK')
                    else:
                        print('NA')
                else:
                    # Not prime, but still need to output something? 
                    # Wait, problem says: "If the integer is prime, it calculates the Euclidean distance..."
                    # So for non-prime, what to output? Re-reading: the problem doesn't specify.
                    # But looking at the output format: "For each integer read... outputs 'OK' or 'NA'"
                    # This suggests every integer gets an output, but the condition is only for primes.
                    # Actually, the problem says: "If the integer is prime, it calculates... outputs 'OK' if the distance is an integer, otherwise 'NA'."
                    # So for non-prime integers, we need to output something. Since the problem doesn't specify, 
                    # but the sample code structure suggests we only process primes, and likely non-primes get 'NA' or nothing.
                    # However, typical problems like this would output 'NA' for non-primes as well, since they don't satisfy the condition.
                    # But let's check the problem statement again: it says "If the integer is prime, it calculates... outputs 'OK' if the distance is an integer, otherwise 'NA'."
                    # This implies that for non-prime integers, we don't do the calculation, but what do we output?
                    # Given the ambiguity, and since the problem says "For each integer read... outputs 'OK' or 'NA'", 
                    # it's reasonable to assume non-primes output 'NA'.
                    print('NA')
                    
            except EOFError:
                break
        
        # Read next coordinate triple
        coord_line = input().split()

if __name__ == "__main__":
    main()

