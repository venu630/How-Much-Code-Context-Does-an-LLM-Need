def main():
    ans=solve()
    if ans is True or ans is False:
        YesNo(ans)
    elif ans is None:
        
    if isinstance(ans, tuple):
        split_print_space(ans)
    else:
        print(ans)
def solve():
    while True:
        w,h=iip()
        if (w, h) == (0, 0):
            
        edge= {}
        for x in range(w):
            for y in range(h):
                edge[x,y]= []
        for i in range(h*2-1):
            [MASK]
        old_route= {(0,0):True}
        que=deque()
        que.append((0,0,1))
        fin=False
        while True:
            if not que:
                print(0)
                
            x,y,depth=que.popleft()
            for x_target, y_target in edge[x, y]:
                if (x_target, y_target) == (w-1, h-1):
                    print(depth+1)
                    fin=True
                    
                if (x_target, y_target) in old_route:
                    
                old_route[x_target,y_target]=True
                que.append((x_target,y_target,depth+1))
            if fin:
                
def kiriage_warizan(a, b):
    
def iip(listed=False):  
    d=input().rstrip("\n").split()
    try:
        ret= [int(i)for i in d]
    except:
        ret= [int(i)if i in _NUMINT_ALL else i for i in d]
        if len(ret) == 1 and listed is False:
             
    if len(ret) == 1 and not listed:
         
     
def iipt(l, listed=True, num_only=True):  
    if isinstance(l, list):
        l=l[0]
    ret= []
    for i in range(l):
        ret.append(iip(listed=listed))
     
def saidai_kouyakusuu(A):  
    l=len(A)
    while True:
        m=min(A)
        mx=max(A)
        if m == mx:
             
        for i in range(l):
            if A[i] % m == 0:
                A[i]=m
            else:
                A[i]%=m
def index_sorted(sorted_list, target):
    idx=bisect_left(sorted_list,target)
    if idx != len(sorted_list) and sorted_list[idx] == target:
         
    else:
         
def time_debug_10percent():
    a=random.randint(0,9)
    if a == 9:
        sys.exit()
def time_debug(t):
    time.sleep(_START_TIME+t-time.time())
    sys.exit()
def make_graph_edge_flat(N):  
    ret= []
    for i in range(N-1):
        a,b,c=iip()
        a-=1
        b-=1
        ret[a].append((b,c))
        ret[b].append((a,c))
     
def sort_tuples(l, index):  
    if isinstance(l, list):
        l.sort(key=lambda x:x[index])
         
    else:
        l=list(l)
          
def count_elements(l):  
    d= {}
    for i in l:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
     
def safeget(l, index, default="exception"):  
    if index >= len(l):                      
        if default == "exception":
              
        else:
             
    elif index < 0:
        if default == "exception":
              
        else:
             
    else:
         
def sortstr(s):  
    
def iip_ord(startcode="a"):  
    if isinstance(startcode, str):
        startcode=ord(startcode)
         input()
def YesNo(s):  
    if s:
        print("Yes")
    else:
        print("No")
def fprint(s):  
    for i in s:
        print(i)
def bitall(N):  
    ret= []
    for i in range(2 ** N):
        a= []
        for j in range(N):
            a.append(i%2)
            i//=2
        ret.append(a)
     
def split_print_space(s):  
    print(" ".join([str(i) for i in s]))
def split_print_enter(s):  
    print("\n".join([str(i) for i in s]))
def soinsuu_bunkai(n):  
    ret= []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n//=i
            ret.append(i)
        if i > n:
            
    if n != 1:
        ret.append(n)
     
def conbination(n, r, mod, test=False):  
    if n <= 0:
         
    if r == 0:
         
    if r < 0:
         
    if r == 1:
         
    ret=1
    for i in range(n - r + 1, n + 1):
        ret*=i
        ret=ret%mod
    bunbo=1
    for i in range(1, r + 1):
        bunbo*=i
        bunbo=bunbo%mod
    ret= (ret*inv(bunbo,mod))%mod
    if test:
        pass
     
def inv(n, mod):  
     
def power(n, p, mod_=mod):  
    if p == 0:
         
    if p % 2 == 0:
         
    if p % 2 == 1:
         
def nibutan_func(func, target, left, right, side="left", seido = 1): 
    l=left
    r=right
    if seido == 1:
        x= (l+r)//2
    else:
        x= (l+r)/2
    while r-l > seido:
        if seido == 1:
            x= (l+r)//2
        else:
            x= (l+r)/2
        if func(x) == target:
            if side == "left":
                r=x
            else:
                l=x
        elif func(x) > target:
            r=x
        else:
            l=x
    if side == "left" and func(r) == target:
         
    elif side != "left" and func(l) == target:
         
    elif side == "left":
         
    else:
         
def nibutan_list(list_, target, side="left"):  
    if not isinstance(list_, list):
        list_=list(list_)
    l=0
    r=len(list_)
    x= (l+r)//2
    while r-l > 1:
        x= (l+r)//2
        if list_[x] == target:
             
        elif list_[x] > target:
            r=x
        else:
            l=x
    if side == "left" or list_[x] == target:
         
    else:
         
class UfTree():
    def __init__(self, maxnum):
        self.parent=list(range(maxnum))
        self._size= [1]*maxnum
        self.rank= [0]*maxnum
    def size(self, a):
         
    def root(self, a):
        rank=0
        cur=a
        while True:
            if self.parent[cur] == cur:
                 
            else:
                self.parent[cur]=self.parent[self.parent[cur]]
                cur=self.parent[cur]
                rank+=1
    def unite(self, a, b):
        ra=self.root(a)
        rb=self.root(b)
        if ra == rb:
             
        self._size[ra]+=self._size[rb]
        self.parent[rb]=ra
         
if __name__ == "__main__":
    main()