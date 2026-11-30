# ... 



 

def solve(N, SS):

    # ... 

    for i, s in enumerate(SS):
        l = len(s)
        if shortest == INF:
            shortest = l
            table[l][s] = set([i])
        elif shortest == l:
            ret += len(table[l][s])
            table[l][s].add(i)
 

        elif shortest > l:
            # progress DP
            [MASK]

    # ... 

    return ret

# ... 


 

def f(s):

    # ... 


# tests

T1 = """
3
abcxyx
cyx
abc
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
1
"""
 

    # ... 

