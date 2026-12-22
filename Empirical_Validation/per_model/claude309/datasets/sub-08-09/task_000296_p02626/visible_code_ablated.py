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
    
      
    
    
    
    
    for i in range(N):
        
        
    if allx==0:
        print(0)
        exit()
        
    if A[0]==1:
        print(-1)
        exit()
        
        
     
        
    def calc(S,T):
        
        if T>S:
            return False
        if (S-T)%2==1:
            return False
        
        
        
        if T==S:
             
             
            
            
            
            [MASK]
                    
            if cnt==1:
                return False
            if a==0: 
                return False
            if b==0: 
                 
            return a
        
        if (S-T)//2 > A[0]:
            return False
        
        
        
         
         
        for i in range(M,-1,-1): 
            
            
            
            if p<=T2:
                
                
            if p<=S2:
                
                
                
            if ft and fs:
                return False
            
            if ft:
                if a+p<=A[0]: 
                    
                else:
                    
                
            
        return a
    

                 
            
            
        
            

    
    for i in range(1,N):
        
        
        
        
        
        if a!=0:
            
            
    if ans==inf:
        
    print(ans)
        
    
            
            
            
        
        
        
        
    
    

main()