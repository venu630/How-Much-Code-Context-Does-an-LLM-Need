import sys

 input()
  input()
  input()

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
    mod=10**9+7
    inf = 10**13
    
    N=I()
    A=LI()
    allx=0
    for i in range(N):
        allx=allx^A[i]
        
        print(0)
        exit()
        
        print(-1)
        exit()
        
        
    M=45 
        
        
             
             
        
        
        
            cnt=0 
            m=inf 
            T2=T
            a=0
            b=0
            [MASK]
                    
                 
            
                 
            
                a-=m 
             
        
             
        
        T2=T
        S2=(S-T)//2
        a=S2 
        b=S2 
        for i in range(M,-1,-1): 
            p=1<<i
            ft=0
            fs=0
                T2-=p
                ft=1
                S2-=p
                fs=1
                
            
                 
            
                
                    a+=p
                    b+=p
                
            
         
    

                 
            
            
        
            

    ans=inf
    for i in range(1,N):
        S=A[0]+A[i]
        T=A[0]^A[i]^allx
        
        a=calc(S,T)
        
            ans=min(ans,A[0]-a)
            
        ans=-1
    print(ans)
        
    
            
            
            
        
        
        
        
    
    

main()