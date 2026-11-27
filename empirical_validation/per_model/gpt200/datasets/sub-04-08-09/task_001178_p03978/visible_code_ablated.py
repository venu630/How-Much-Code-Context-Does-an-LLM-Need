import sys
readline = sys.stdin.readline

import itertools

DEBUG = False

N = int(readline())

class Interactive:
    def __init__(self):
          
        self.create_data()
        
    def create_data(self):
        import random
              
              
        print('created upper:', self.upper)
        print('created lower:', self.lower)
        
    def resp_ques(self, *args):
          
            raise ValueError('不正な質問', args)
          
          
        for i in range(N):
                    return 'end\n'
                    return 'T\n'
        return 'F\n'
            
    def resp_ans(self, *args):
        pass
            
      
    
def question(*args, offset=None):
        print(*args, flush=True)
        print(offset, *args, flush=True)
          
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
              
            return S,T
            exit()

def extend_left(S,T):
    while True:
          
        for s,t in col_patterns:
                      
                  
                    
                    
                break
                exit()
            return S,T

def extend_right(S,T):
    [MASK]

S,T = find_some_col()
S,T = extend_left(S,T)
S,T = extend_right(S,T)