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
      
      
       
           
           
           
      

    for x in list("()+-*@"):
             
      
      
      
    for s in S.split():
        [MASK]
 
          
      
      
     
    def get_pair(i):
        while P[i] != -1:
              
        return i
    
    if len(O):
        for _, _, i in O:
            if V[i] == "-": # 単項演算子
                  
                G[i].append(r)
                  
            else: # 二項演算子
                    
                G[i].extend([l, r])
                    
          
    else:
        assert   
          
    return G, V, p
 

def calculate(G, V, p, X):
      
    def call(i):
        if V[i] in variables:
            return X[V[i]]
        elif V[i] == "T":
            return True
        elif V[i] == "F":
            return False
        elif V[i] == "-":
            return not call(G[i][0])
        elif V[i] == "@":
              
              
            return not (x==True and y==False)
        elif V[i] == "*":
              
              
            return x & y
        elif V[i] == "+":
              
              
            return x | y
        else:
            raise
    return call(p)


S = input()
while S != "#":
        
      
    for Y in product([True, False], repeat=11):
          
        for i in range(11):
              
            
             
            
             
        if l != r:
            print("NO")
            break
    else:
        print("YES")
      input()