# ... 



 

def solve(S, T):

    # ... 

    #dprint('td', td)
 

    sb = [[[] for _ in range(sn + 2)] for _ in range(2)]
    for b in (0, 1):
        for i in range(sn + 1):
            sb[b][sd[b][i]].append(i)
        sb[b][sn + 1].append(sn + 1)
    tb = [[[] for _ in range(tn + 2)] for _ in range(2)]
    for b in (0, 1):
        for i in range(tn + 1):
            tb[b][td[b][i]].append(i)
        tb[b][tn + 1].append(tn + 1)
    #dprint('sb', sb)
    #dprint('tb', tb)
 

    INF = max(sn, tn) + 2
    arr_temp = [INF] * (tn + 2)
    dists = [array.array('i', arr_temp) for _ in range(sn + 2)]
    q = set()
    q.add((sn + 1, tn + 1))
    d = 0
    [MASK]

 
    #dprint('dists', dists)
 

    # ... 

    return ''.join(ans)
 


###############################################################################

# AUXILIARY FUNCTIONS
 

    # ... 



