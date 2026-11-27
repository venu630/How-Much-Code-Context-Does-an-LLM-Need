import sys
input = sys.stdin.readline

N,K=map(int,input().split())
A=list(map(int,input().split()))

# Segment tree(1-indexed,再帰を使わないもの,最小値を求める)

seg_el=1<<(N.bit_length())# Segment treeの台の要素数
SEG=[1<<30]*(2*seg_el)# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

for i in range(N):# Aを対応する箇所へupdate
    

for i in range(seg_el-1,0,-1):# 親の部分もupdate
    

def update(n,x,seg_el):# A[n]をxへ更新（反映）
    
    
    # 子ノードへ
    
    while i!=0:
        
        
        
def getvalues(l,r):# 区間[l,r)に関するminを調べる
    
    
    

    [MASK]

    return ANS

SEG2=[1<<30]*(2*seg_el)# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

for i in range(N):# Aを対応する箇所へupdate
    

for i in range(seg_el-1,0,-1):# 親の部分もupdate
    

def update2(n,x,seg_el):# A[n]をxへ更新（反映）
    
    
    # 子ノードへ
    
    while i!=0:
        
        
        
def getvalues2(l,r):# 区間[l,r)に関するmaxを調べる
    
    
    

    while L<R:
        if L & 1:
              
            

        if R & 1:
            
              
        
        

    return ANS

# UnionFind

Group=[i for i in range(N-K+1)]# グループ分け.Group[i]=jのときiとjは同じグループ

def find(x):# find(a)=find(b)のとき同じグループ
    if Group[x]==-1:
        return -1
    
    while Group[x] != x:
        
    return x

def Union(x,y):  # xとyが同じグループになるよう更新
    if find(x) != find(y):
        

count=0
for i in range(1,N):
    if A[i]>A[i-1]:
        
    else:
        
    if count>=K-1:
        
    

for i in range(N-K):
    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,)

B=[find(x) for x in range(N-K+1)]
#print(B)
print(len(set(B)))