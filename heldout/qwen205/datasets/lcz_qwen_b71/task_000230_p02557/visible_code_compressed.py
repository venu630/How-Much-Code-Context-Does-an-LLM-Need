# ... 



 

def solve(N, AS, BS):

    acount = [0] * (N + 10)
    bcount = [0] * (N + 10)
    for i in range(N):
        acount[AS[i]] += 1
        bcount[BS[i]] += 1
 

    # ... 

    debug("queue", queue)
    ret = []
    for i in range(N):
        cx, x = heappop(queue)
        [MASK]
 

    # ... 


 

def main():

    # parse input
    N = int(input())
    AS = list(map(int, input().split()))
    BS = list(map(int, input().split()))
    solve(N, AS, BS)
 


# tests

T01 = """
2
1 1
1 1
"""

TEST_T01 = """
>>> as_input(T01)
>>> main()
No
"""
 

T02 = """
2
1 1
1 2
"""

TEST_T02 = """
>>> as_input(T02)
>>> main()
No
"""
 

    # ... 

