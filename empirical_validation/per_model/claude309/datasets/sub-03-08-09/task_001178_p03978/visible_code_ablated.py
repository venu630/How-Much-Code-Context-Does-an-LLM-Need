import sys
readline = sys.stdin.readline

import itertools

DEBUG = False

N = int(readline())

          
        self.create_data()
        
        import random
              
              
        print('created upper:', self.upper)
        print('created lower:', self.lower)
        
          
        if len(args) != 1:
            raise ValueError('不正な質問', args)
          
          
        for i in range(N):
            if S == self.lower[i:i+L] and T == self.upper[i:i+L]:
                if len(S) == N:
                    return 'end\n'
                else:
                    return 'T\n'
        return 'F\n'
            
        pass
            
if DEBUG:
      
    
    if offset is None:
        print(*args, flush=True)
    else:
        print(offset, *args, flush=True)
    if DEBUG:
          
        print(resp)
        return resp
    else:
        return readline()
    
    if offset is None:
        print(*args, flush=True)
    else:
        print(offset, *args, flush=True)
    if DEBUG:
        interactive.resp_ans(*args)
    else:
        exit()

col_patterns = tuple(itertools.product('.#', repeat=2))

    for S,T in col_patterns:
              
        if resp == 'T':
            return S,T
        if resp == 'end':
            exit()

    while True:
          
        for s,t in col_patterns:
                      
            if resp == 'T':
                  
                    
                    
                break
            elif resp == 'end':
                exit()
        if not flag:
            return S,T

    [MASK]

S,T = find_some_col()
S,T = extend_left(S,T)
S,T = extend_right(S,T)