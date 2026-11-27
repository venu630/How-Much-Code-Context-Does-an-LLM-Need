    S=S+"$"
    cur=0
        nonlocal cur
        res= []
        op='+'
        [MASK]
        r= []
            k0,es0=e0
                k1,es1=e1
                if es0 == es1:
                    e1[0]+=k0
                    
                r.append(e0)
        res=list(filter(lambda x:x[0]!=0,r))
        res.sort()
         
        nonlocal cur
        res= [[1, []]]
            r=idt()
            r0= []
                    d= {}
                        d[k]=d.get(k,0)+v
                        d[k]=d.get(k,0)+v
                    *es,=d.items()
                    es.sort()
                    r0.append([v0*v1,es])
            res=r0
                cur+=1
            if S[cur] in '+-$)':
                
         
        nonlocal cur
            cur+=1
        if S[cur] == '(':
            cur+=1
            r=expr()
            cur+=1
        elif S[cur] in digits:
            v=number()
            r= [[v, []]]
        else:
            c=S[cur]
            cur+=1
                cur+=1
            if S[cur] == '^':
                cur+=1
                    cur+=1
                v=number()
            else:
                v=1
            r= [[1, [(c,v)]]]
         
        nonlocal cur
        v=0
            c=S[cur]
            if c not in digits:
                
            v=10*v+int(c)
            cur+=1
         
    res=expr()
     
    s0=readline().strip()
    if s0 == '.':
         
    d0=convert(s0)
        s=readline().strip()
        if s == '.':
            
        d=convert(s)
        write("yes\n" if d0 == d else "no\n")
    write(".\n")
     
    ...