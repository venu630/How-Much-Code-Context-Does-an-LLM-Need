from math import gcd

n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

class Seg_min():
    def __init__(self,x):
        #####単位元######
          
          

          

        #num_max:n以上の最小の2のべき乗
         
          

        for i,num in enumerate(x, self.num_max):
              
        for i in range(self.num_max-1,0,-1):
                

    def update(self,i,x):
          
          
        while(i>0):
              
                

    def query(self,i,j):
          
        if i>=j:
            return res
          
           
        [MASK]
        return res


class Seg_max():
    def __init__(self,x):
        #####単位元######
            
          

          

        #num_max:n以上の最小の2のべき乗
         
          

        for i,num in enumerate(x, self.num_max):
              
        for i in range(self.num_max-1,0,-1):
                

    def update(self,i,x):
          
          
        while(i>0):
              
                

    def query(self,i,j):
          
        if i>=j:
            return res
          
           
        while(i<=j):
            if(i==j):
                  
                break
            if(i&1):
                  
                  
            if(not j&1):
                  
                  
              
              
        return res

# aの最大値のindexを取得
max_ind = 0
max_num = -1
for ind,i in enumerate(a):
    if(i > max_num):
          
          

# max_ind が先頭になるように順番を変更
a = a[max_ind:] + a[:max_ind]
b = b[max_ind:] + b[:max_ind]

# Aiが大きい順に探索する。その順番を取得しておく。
order = [(i,ind) for ind,i in enumerate(a)]
order.sort(reverse=True)

# 累積和を作る。
# cs1は普通のBiの累積和
# cs2はi*Biの累積和
cs1_l = [0] * (n)
cs2_l = [0] * (n)
cs1_r = [0] * (n+1)
cs2_r = [0] * (n+1)

for i in range(1,n):
        
        

for i in range(1,n):
        
        

# 1週して戻ってくる点を追加しておく
a.append(a[0])
b.append(b[0])

# ゲームを終了する位置を記録・取得するためにセグ木を使う
seg_left = Seg_max( [0]*(n+1) )
seg_right = Seg_min( [n]*(n+1) )

# すべての点について、終了するかしないかを記録しておく。
end = [0] * (n+1)
end[0] = 1
end[-1] = 1

# 終了しない場合の期待値計算の関数
def calc_ex(ind):
      
      

        
      
      
    # left-ind
            
        

    # ind-right
            
        

              

    return ex,div


# Aiが大きい順に期待値計算をして、終了するかどうか判断。
# A0は絶対に終了すべきなのでskip
for ai,ind in order:
    if(ind==0):
        continue

      
    if(ai*div > ex):
          
        seg_left.update(ind,ind)
        seg_right.update(ind,ind)

# 終了すべきポイントがわかったので期待値合計を計算
ans = [0] * (n)
for ind,flag in enumerate(end[:-1]):
    if(flag==1):
          
    else:
          
          

lcm = 1
for ex,div in ans:
      

ans_num = 0
for ex,div in ans:
      

print(ans_num/(lcm*n))