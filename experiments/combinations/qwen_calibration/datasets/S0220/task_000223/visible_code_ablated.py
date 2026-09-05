import sys
input = sys.stdin.readline

N,K=map(int,input().split())
A=list(map(int,input().split()))

# Segment tree(1-indexed,再帰を使わないもの,最小値を求める)

seg_el=1<<(N.bit_length())# Segment treeの台の要素数
SEG=[1<<30]*(2*seg_el)# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

# Aを対応する箇所へupdate
    

# 親の部分もupdate
    

# A[n]をxへ更新（反映）
    
    
    # 子ノードへ
    
        
        
        
# 区間[l,r)に関するminを調べる
    
    
    

    [MASK]

     

SEG2=[1<<30]*(2*seg_el)# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

# Aを対応する箇所へupdate
    

# 親の部分もupdate
    

# A[n]をxへ更新（反映）
    
    
    # 子ノードへ
    
        
        
        
# 区間[l,r)に関するmaxを調べる
    
    
    

              
            

            
              
        
        

     

# UnionFind

Group=[i for i in range(N-K+1)]# グループ分け.Group[i]=jのときiとjは同じグループ

# find(a)=find(b)のとき同じグループ
         
    
        
     

# xとyが同じグループになるよう更新
        

count=0
        
        
        
    

        Union(i,)

B=[find(x) for x in range(N-K+1)]
#print(B)
print(len(set(B)))