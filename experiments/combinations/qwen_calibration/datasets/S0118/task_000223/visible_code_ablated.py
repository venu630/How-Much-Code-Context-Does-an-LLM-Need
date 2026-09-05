import sys




# Segment tree(1-indexed,再帰を使わないもの,最小値を求める)

# Segment treeの台の要素数
# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

# Aを対応する箇所へupdate
    SEG[i+seg_el]=A[i]

# 親の部分もupdate
    SEG[i]=min(SEG[i*2],SEG[i*2+1])

# A[n]をxへ更新（反映）
    i=n+seg_el
    SEG[i]=x
    i>>=1# 子ノードへ
    
        SEG[i]=min(SEG[i*2],SEG[i*2+1])
        i>>=1
        
# 区間[l,r)に関するminを調べる
    L=l+seg_el
    R=r+seg_el
    ANS=1<<30

    [MASK]

     

# 1-indexedなので、要素数2*seg_el.Segment treeの初期値で初期化

# Aを対応する箇所へupdate
    SEG2[i+seg_el]=A[i]

# 親の部分もupdate
    SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])

# A[n]をxへ更新（反映）
    i=n+seg_el
    SEG2[i]=x
    i>>=1# 子ノードへ
    
        SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])
        i>>=1
        
# 区間[l,r)に関するmaxを調べる
    L=l+seg_el
    R=r+seg_el
    ANS=-1

        if L & 1:
            ANS=max(ANS , SEG2[L])
            L+=1

        if R & 1:
            R-=1
            ANS=max(ANS , SEG2[R])
        L>>=1
        R>>=1

     

# UnionFind

# グループ分け.Group[i]=jのときiとjは同じグループ

# find(a)=find(b)のとき同じグループ
    if Group[x]==-1:
         
    
        x=Group[x]
     

# xとyが同じグループになるよう更新
    if find(x) != find(y):
        Group[find(y)]=Group[find(x)]=min(find(y),find(x))

    if A[i]>A[i-1]:
        count+=1
    else:
        count=0
    if count>=K-1:
        Group[i-K+1]=-1
    

    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,i+1)

#print(B)
