# -*- coding: utf-8 -*-
from itertools import product
"""
-> は @と表記する
"""



def parse(S):
    """
    構文木を返す
    Sは普通の記法の式
    opは優先順序　通常は(*/: 1, +-: 2)
    """
    S = "{}".format(S)
    V = []
    op = {"-": 1,
          "+": 2,
          "*": 2,
          "@": 2}
    variables = list("abcdefghijk")

    for x in list("()+-*@"):
        S = S.replace(x, " {} ".format(x))
    i = 0
    rank = 0
    O = []
    for s in S.split():
        [MASK]
 
    G = [[] for _ in range(len(V))]
    P = [-1]*len(V)
    O = sorted(O)

# ... 



    def call(i):

    # ... 

            raise
    return call(p)
 


S = input()

while S != "#":
    L, R = S.replace("->", "@").split("=")
    abc = list("abcdefghijk")
    for Y in product([True, False], repeat=11):
        X = dict()
        for i in range(11):
            X[abc[i]] = Y[i]
        G, V, p = parse(L)
        l = calculate(G, V, p, X)
        G, V, p = parse(R)
        r = calculate(G, V, p, X)
        if l != r:
            print("NO")
            break
    else:

    # ... 