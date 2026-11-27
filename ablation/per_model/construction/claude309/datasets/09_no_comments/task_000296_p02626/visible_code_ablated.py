import sys
input = sys.stdin.readline

def I(): return int(input())
def MI(): return map(int, input().split())
def LI(): return list(map(int, input().split()))

"""
全部の山のxorを0にしたい
変化する山は2つだけ，1とどこか．
1番目の山からi番目の山に移動するものとする．
この2つの山を使って，うまく目標T（2~Nのうちi番目だけのぞいた全てのxor）を作れるか

2つの山をごちゃ混ぜにして，aとbの二つに分けるものとする
和  :S=A[0] + A[i]
xor :T

Tのbitが立っている場合，aとbの同じ位置では片方しかbitが立っていない
それ以外の場所ではaとbのbitが同じ．

j桁目のbitをxjとする，
bitの立ち方が違うとろの和は当然Tなので
bitの立ち方が同じ桁の総和を考えると
これが S-T　になるので2で割ればどのbitが立つべきかわかる 

例)
5,3,4でi=2なら
5,3をごちゃ混ぜにして，S=8でT=4を作りたい


a= x3  1  x1  x0
b= x3  0  x1  x0

2*(x3+x1+x0) = 8-4
x3 + x1 + x0 =2 
なのでx1だけ立てれば良い

---

1番目の山からしか動かせないので，このa,bが必ずしも作れるとは限らない，
a,bのうち小さい方がA[0]以下なら良い．
片方をできるだけ小さくしたいので，Tで立っているbitはどちらかに固める

"""
def main():
    mod=10**9+7
    inf = 10**13
    
    N=I()
    A=LI()
    allx=0
    for i in range(N):
        allx=allx^A[i]
        
    if allx==0:
        print(0)
        exit()
        
    if A[0]==1:
        print(-1)
        exit()
        
        
    M=45 
        
    def calc(S,T):
        
        if T>S:
            return False
        if (S-T)%2==1:
            return False
        
        
        
        if T==S:
            cnt=0 
            m=inf 
            T2=T
            a=0
            b=0
            [MASK]
                    
            if cnt==1:
                return False
            if a==0: 
                return False
            if b==0: 
                a-=m 
            return a
        
        if (S-T)//2 > A[0]:
            return False
        
        T2=T
        S2=(S-T)//2
        a=S2 
        b=S2 
        for i in range(M,-1,-1): 
            p=1<<i
            ft=0
            fs=0
            if p<=T2:
                T2-=p
                ft=1
            if p<=S2:
                S2-=p
                fs=1
                
            if ft and fs:
                return False
            
            if ft:
                if a+p<=A[0]: 
                    a+=p
                else:
                    b+=p
                
            
        return a
    

                 
            
            
        
            

    ans=inf
    for i in range(1,N):
        S=A[0]+A[i]
        T=A[0]^A[i]^allx
        
        a=calc(S,T)
        
        if a!=0:
            ans=min(ans,A[0]-a)
            
    if ans==inf:
        ans=-1
    print(ans)
        
    
            
            
            
        
        
        
        
    
    

main()