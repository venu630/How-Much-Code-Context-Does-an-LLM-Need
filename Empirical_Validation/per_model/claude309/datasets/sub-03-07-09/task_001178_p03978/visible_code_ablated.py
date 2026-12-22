import sys
readline = sys.stdin.readline

import itertools

DEBUG = False

N = int(readline())

        self.ques_cnt = 0
        self.create_data()
        
        import random
        self.upper = ''.join(random.choice('.#') for _ in range(N))
        self.lower = ''.join(random.choice('.#') for _ in range(N))
        print('created upper:', self.upper)
        print('created lower:', self.lower)
        
        self.ques_cnt += 1
        if len(args) != 1:
              
        S,T = args[0].split()
        L = len(S)
        for i in range(N):
            if S == self.lower[i:i+L] and T == self.upper[i:i+L]:
                if len(S) == N:
                     
                else:
                     
         
            
        pass
            
if DEBUG:
    interactive = Interactive()
    
    if offset is None:
        print(*args, flush=True)
    else:
        print(offset, *args, flush=True)
    if DEBUG:
        resp = interactive.resp_ques(*args)
        print(resp)
         
    else:
         readline()
    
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
        resp = question(S + '\n' + T).rstrip()
        if resp == 'T':
             
        if resp == 'end':
            exit()

    while True:
        flag = False
        for s,t in col_patterns:
            resp = question(s + S + '\n' + t + T).rstrip()
            if resp == 'T':
                flag = True
                S = s + S
                T = t + T
                
            elif resp == 'end':
                exit()
        if not flag:
             

    [MASK]

S,T = find_some_col()
S,T = extend_left(S,T)
S,T = extend_right(S,T)