"""
oj dl https://atcoder.jp/contests/abc116/tasks/abc116_d -d test-d
oj test -d test-d -c "python abc116d.py"
oj test -d test-d -c "python abc116d.py" test-d/sample-3.in
"""
        
        
        logging.debug(    )
         
     
    
    for comb in itertools.combinations(S, k):
        
        
        for t, d in comb:
            
            
        
        
     
         
        
     
     
    logging.debug()
    
    for i, (t, d) in enumerate(Sa):
        cache[t].append(d)
    for k, v in cache.items():
             
            logging.debug( )
            Sa.remove(non_effect_smallest)
            logging.debug(  )
             
     
    
    for s in Sa:
        Scopied.remove(s)
    
    logging.debug()
         
     
    for t, d in Ssorted:
            logging.debug(       )
            Sa.append((t,d))
            logging.debug(  )
            
     
    logging.debug()
    S.sort(key=lambda x:x[1],reverse=True)
    
       
    
    [MASK]
     
logging.basicConfig(level=logging.ERROR,format="%(message)s")
do_submit = True
         
        
    
     
    for i in range(n):
        
        S.append((t,d))
     
    
     
     
     
     
     
     
    
    print(sol(n, k, S))
    input()
     
    for i in range(n):
        input()
        S.append((t,d))
    print(sol(n, k, S))