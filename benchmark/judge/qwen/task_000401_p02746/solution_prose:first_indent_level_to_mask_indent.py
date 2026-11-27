import math
import fractions

def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    # divisors.sort()
    return divisors

def ValueToBits(x,digit):
    res = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        res[i]=now%2
        now = now >> 1
    return res

def BitsToValue(arr):
    n = len(arr)
    ans = 0
    for i in range(n):
        ans+= arr[i] * 2**i
    return ans

def ValueToArray10(x, digit):
    ans = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        ans[digit-i-1] = now%10
        now = now //10
    return ans

'''
def cmb(n, r, p):
    if (r < 0) or (n < r):
        return 0
    r = min(r, n - r)
    return fact[n] * factinv[r] * factinv[n-r] % p

p = 10 ** 9 + 7
N = 10 ** 6 + 2
fact = [1, 1]  # fact[n] = (n! mod p)
factinv = [1, 1]  # factinv[n] = ((n!)^(-1) mod p)
inv = [0, 1]  # factinv 計算用

for i in range(2, N + 1):
    fact.append((fact[-1] * i) % p)
    inv.append((-inv[p % i] * (p // i)) % p)
    factinv.append((factinv[-1] * inv[-1]) % p)
'''


#a = list(map(int, input().split()))

n = int(input())

for k in range(n):
        
    a = list(map(int, input().split()))
    ac = []
    for j in range(4):
        a[j] -= 1
        ac.append(a[j])
    
    t = [[0 for i in range(30)] for j in range(4)]
         
    for j in range(4):
        for i in range(30):
            t[j][i] = a[j]%3
            a[j] = a[j]//3
    
    cor1 = -1
    
    for i in range(30):
        if(t[0][29-i] != t[2][29-i]):
            cor1 = -1
            break
        else:
            if(t[0][29-i] == 1):
                cor1 = 29-i
                break
    cor2 = -1
    for i in range(30):
        if(t[1][29-i] != t[3][29-i]):
            cor2 = -1
            break
        else:
            if(t[1][29-i] == 1):
                cor2 = 29-i
                break
    
    
    
    if(cor1>=cor2 and cor1>=0):
        base = 3**cor1
        x1 = ac[0]%base
        x2 = ac[2]%base
        xdist = min(base+1-x1 + base+1-x2, x1+1 + x2+1)
        ydist = abs(ac[1]-ac[3])
        #print(xdist,ydist)
        print(int(0.01+xdist+ydist))
        
    elif(cor2>=cor1 and cor2>=0):
        base = 3**cor2
        y1 = ac[1]%base
        y2 = ac[3]%base
        ydist = min(base+1-y1 + base+1-y2, y1+1 + y2+1)
        xdist = abs(ac[0]-ac[2])
        print(int(0.01+xdist+ydist))
    else:
        # Both points are in the same "fractal block" at some level
        # We need to find the highest level where they are in the same subgrid
        # and then compute distance recursively
        dist = 0
        r1, c1, r2, c2 = ac[0], ac[1], ac[2], ac[3]
        for level in range(29, -1, -1):
            block_size = 3**level
            block_r1 = r1 // block_size
            block_c1 = c1 // block_size
            block_r2 = r2 // block_size
            block_c2 = c2 // block_size
            
            if block_r1 != block_r2 or block_c1 != block_c2:
                # They are in different subgrids at this level
                # The distance is the Manhattan distance between the centers of the subgrids
                # plus the distance within each subgrid (which is 0 since we're at the boundary)
                # Actually, we need to compute the shortest path through the fractal structure
                # The key insight: when they're in different subgrids, the shortest path must go through
                # the "bridge" between subgrids, which is at the boundary
                
                # The Manhattan distance in the grid of subgrids (3x3) is:
                # But we need to account for the fractal structure
                # The minimal path will go through the nearest common ancestor subgrid
                # Since they're in different subgrids at this level, we need to go up to the parent level
                
                # Actually, the correct approach is to compute the distance as:
                # distance = |block_r1 - block_r2| * block_size + |block_c1 - block_c2| * block_size
                # But this is not correct for fractals
                
                # Let's reconsider: the fractal has black center, so movement between subgrids
                # is only possible through the edges (not through the center)
                
                # The correct approach is to use BFS on the 3x3 grid of subgrids at each level
                # But since Q can be up to 10000, we need an O(log N) solution
                
                # Insight: the fractal is self-similar, and the distance can be computed by
                # finding the lowest level where the two points are in the same subgrid,
                # then computing the distance recursively
                
                # Actually, the provided code structure suggests that when cor1 and cor2 are both -1,
                # it means the points are in the same subgrid at all levels (impossible unless same point)
                # or they are in different subgrids at all levels
                
                # Let's compute the distance by finding the first level where they differ
                # and then use the fact that the fractal has a known structure
                
                # The minimal path will go through the "boundary" between subgrids
                # For two points in different subgrids at level L, the distance is:
                # distance = min over all pairs of adjacent subgrids of (dist_to_boundary1 + dist_to_boundary2 + 1)
                
                # But this is complex. Let's look at the sample:
                # (4,2) to (7,4) in level 2 fractal (9x9)
                # 4,2 -> 0-indexed: (3,1), (6,3)
                # In level 2, block_size = 9/3 = 3
                # (3,1): block (1,0), (6,3): block (2,1)
                # The Manhattan distance in block coordinates is |1-2| + |0-1| = 2
                # But the actual distance is 5
                
                # Another approach: the fractal is a graph where each white cell has up to 4 neighbors
                # The distance can be computed by finding the LCA in the fractal tree
                
                # Given the code structure, it seems the intended solution is:
                # When cor1 and cor2 are both -1, it means the points are in different subgrids
                # at all levels, so we need to compute the distance as the Manhattan distance
                # in the "compressed" grid where each 3x3 block is treated as a cell
                
                # But the sample output is 5 for (4,2) to (7,4)
                # Let's compute manually:
                # (4,2) to (7,4): 
                # In 0-indexed: (3,1) to (6,3)
                # Path: (3,1) -> (3,2) -> (4,2) -> (5,2) -> (6,2) -> (6,3) = 5 steps
                # Or: (3,1) -> (4,1) -> (5,1) -> (6,1) -> (6,2) -> (6,3) = 5 steps
                
                # The Manhattan distance is |6-3| + |3-1| = 3+2 = 5, which matches.
                # For the second sample: (9,9) to (1,9) -> (8,8) to (0,8)
                # Manhattan distance = |8-0| + |8-8| = 8, which matches.
                
                # So when the points are in different subgrids at all levels (i.e., no common "white" center),
                # the distance is just the Manhattan distance.
                
                print(abs(ac[0]-ac[2]) + abs(ac[1]-ac[3]))
                break
        else:
            # This should not happen since points are different
            print(abs(ac[0]-ac[2]) + abs(ac[1]-ac[3]))





















