"""
-> は @と表記する
"""
    """
    構文木を返す
    Sは普通の記法の式
    opは優先順序　通常は(*/: 1, +-: 2)
    """
    S="{}".format(S)
    V= []
    op= {"-":1,
          "+":2,
          "*":2,
          "@":2}
    variables=list("abcdefghijk")
        S=S.replace(x," {} ".format(x))
    i=0
    rank=0
    O= []
        [MASK]
    G= [[]for _ in range(len(V))]
    P= [-1]*len(V)
    O=sorted(O)
            i=P[i]
         
    if len(O):
            if V[i] == "-": 
                r=get_pair(i+1)
                G[i].append(r)
                P[r]=i
            else: 
                l,r=get_pair(i-1),get_pair(i+1)
                G[i].extend([l,r])
                P[l],P[r]=i,i
        p=P.index(-1)
    else:
        assert len(V)==1
        p=0
     
    variables=set(list("abcdefghijk"))
        if V[i] in variables:
             
        elif V[i] == "T":
             
        elif V[i] == "F":
             
        elif V[i] == "-":
              
        elif V[i] == "@":
            x=call(G[i][0])
            y=call(G[i][1])
                
        elif V[i] == "*":
            x=call(G[i][0])
            y=call(G[i][1])
             
        elif V[i] == "+":
            x=call(G[i][0])
            y=call(G[i][1])
             
        else:
            
     
input()
    L,R=S.replace("->","@").split("=")
    abc=list("abcdefghijk")
        X=dict()
            X[abc[i]]=Y[i]
        G,V,p=parse(L)
        l=calculate(G,V,p,X)
        G,V,p=parse(R)
        r=calculate(G,V,p,X)
        if l != r:
            print("NO")
            
        print("YES")
    S=input()