sys.setrecursionlimit(1<<25)
def read_ints():
     
def read_a_int():
     
def read_tuple(H):
    '''
    H is number of rows
    '''
    ret= []
    for _ in range(H):
        ret.append(tuple(map(int,.split())))
     
def read_col(H, n_cols):
    '''
    H is number of rows
    n_cols is number of cols
    A列、B列が与えられるようなとき
    '''
    ret= [[]for _ in range(n_cols)]
    for _ in range(H):
        tmp=list(map(int,.split()))
        for col in range(n_cols):
            ret[col].append(tmp[col])
     
def read_matrix(H):
    '''
    H is number of rows
    '''
    ret= []
    for _ in range(H):
        ret.append(list(map(int,.split())))
     
def read_map(H):
    '''
    H is number of rows
    文字列で与えられた盤面を読み取る用
    '''
        
def read_map_as_int(H):
    '''
    #→1,.→0として読み込む
    '''
    ret= []
    for _ in range(H):
        ret.append([1if s=='#'else 0for s in [:-1]])
     


def lcm(a, b):
    g=gcd(a,b)
     

for s in S:
    tmp[s]-=1
        n_diff=tmp['G']*tmp['B']
        n_diff=tmp['R']*tmp['B']
        n_diff=tmp['G']*tmp['R']
    total+=n_diff
[MASK]

