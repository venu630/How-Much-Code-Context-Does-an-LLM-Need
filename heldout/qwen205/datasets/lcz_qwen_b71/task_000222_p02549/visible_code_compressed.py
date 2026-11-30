# ... 





def solve(N, K, SS):
    count = [0] * (N + 10)
    count[0] = 1
    accum = [0] * (N + 10)
    accum[0] = 1

    [MASK]

    # ret = f(N - 1)
    ret = count[N - 1]
    return ret % MOD


 

def main():

    # parse input
    N, K = map(int, input().split())
    SS = []
    for i in range(K):
        SS.append(tuple(map(int, input().split())))
    print(solve(N, K, SS))
 


# tests

    # ... 

TEST_T1 = """
>>> as_input(T1)
>>> main()
4
"""
 

    # ... 

TEST_T4 = """
>>> as_input(T4)
>>> main()
221823067
"""
 

    # ... 

