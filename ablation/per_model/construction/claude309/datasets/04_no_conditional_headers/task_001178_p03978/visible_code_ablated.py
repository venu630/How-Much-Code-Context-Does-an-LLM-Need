import sys
readline = sys.stdin.readline

import itertools

# DEBUG = True
DEBUG = False

N = int(readline())

class Interactive:
    def __init__(self):
        self.ques_cnt = 0
        self.create_data()
        
    def create_data(self):
        import random
        self.upper = ''.join(random.choice('.#') for _ in range(N))
        self.lower = ''.join(random.choice('.#') for _ in range(N))
        print('created upper:', self.upper)
        print('created lower:', self.lower)
        
    def resp_ques(self, *args):
        self.ques_cnt += 1
            raise ValueError('不正な質問', args)
        S,T = args[0].split()
        L = len(S)
        for i in range(N):
                    return 'end\n'
                    return 'T\n'
        return 'F\n'
            
    def resp_ans(self, *args):
        pass
            
    interactive = Interactive()
    
def question(*args, offset=None):
        print(*args, flush=True)
        print(offset, *args, flush=True)
        resp = interactive.resp_ques(*args)
        print(resp)
        return resp
        return readline()
    
def answer(*args, offset=None):
        print(*args, flush=True)
        print(offset, *args, flush=True)
        interactive.resp_ans(*args)
        exit()

col_patterns = tuple(itertools.product('.#', repeat=2))

def find_some_col():
    for S,T in col_patterns:
        resp = question(S + '\n' + T).rstrip()
            return S,T
            exit()

def extend_left(S,T):
    while True:
        flag = False
        for s,t in col_patterns:
            resp = question(s + S + '\n' + t + T).rstrip()
                flag = True
                S = s + S
                T = t + T
                break
                exit()
            return S,T

def extend_right(S,T):
    [MASK]

S,T = find_some_col()
S,T = extend_left(S,T)
S,T = extend_right(S,T)