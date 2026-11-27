#[0,0]が白い一辺Kの四角の左下隅にあるとして，全部の希望ますが，市松模様のどの位置にいるか調べる？
#各希望マスに関して，[0,0]がどの範囲で動いても大丈夫かを調べる（グリッドが固定されているイメージ？）
#2次元累積和

import sys
input = sys.stdin.readline

N,K=map(int,input().split())
S=[[0]*(2*K+1) for _ in range(2*K+1)]


#スタート位置9箇所
dx=[0,0,K,2*K,K,0,-K,-2*K,-K,2*K,2*K,-2*K,-2*K]
dy=[0,2*K,K,0,-K,-2*K,-K,0,K,2*K,-2*K,2*K,-2*K]

#点aが(2K-1)の正方形の中にあるか?
def ch(a):
    
    
    if 0<=ax and ax<=2*K-1:
        if 0<=ay and ay<=2*K-1:
            return True
    return False

#4点a,b,c,dのいずれかは正方形内にある？
def ch4(a,b,c,d):
    
    for i in range(4):
        if ch(Li[i]):
            return True
    return False

#最小を0，最大を2K-1に丸める．
def app(a):
    
    for i in range(2):
        
        if aa[i]<0:
            
        elif aa[i]>2*K-1:
            
    return aa
    
#点aに対応するところにbwを与える
def paint(a,bw):
    
    return 0
    
    
    


for _ in range(N):
    input()
    
    
    if sc=="W":
        
    else:
        #該当箇所を-1する
        
    #スタート位置12箇所
    
    for i in range(len(dx)):
        #左下
        #右上
        
        
        
        [MASK]
            
    if bw==-1:#該当箇所が-1されているので，全部を+1する
        
        
        
        
            
            

#累積    
for i in range(2*K+1):
    for j in range(2*K):
        
        
for j in range(2*K+1):
    for i in range(2*K):
        
        
        
ans=0
for i in range(2*K+1):
    for j in range(2*K+1):
        if S[i][j]>ans:
            
          
        
print(ans)