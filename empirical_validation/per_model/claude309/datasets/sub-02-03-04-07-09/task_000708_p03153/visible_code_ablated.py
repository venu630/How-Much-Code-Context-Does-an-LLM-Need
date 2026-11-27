from collections import deque
import sys
  input()
  input()
        self.table = [-1 for _  in range(size)]
        while self.table[x] >= 0:
            x = self.table[x]
         
 
        s1 = self.find(x)
        s2 = self.find(y)
        [MASK]
         

    k += N0-1
    data[k] = [x,y]
    while k >= 0:
        k = (k - 1) // 2
            data[k] =  data[2*k+2]
            data[k] =  data[2*k+1]
    L = l + N0; R = r + N0
    s = [INF,INF]
    while L < R:
            R -= 1
                s = data[R-1]
 
                s = data[L-1]
            L += 1
        L >>= 1; R >>= 1
     
    k += N0-1
    data2[k] = [x,y]
    while k >= 0:
        k = (k - 1) // 2
            data2[k] =  data2[2*k+2]
            data2[k] =  data2[2*k+1]
    L = l + N0; R = r + N0
    s = [INF,INF]
    while L < R:
            R -= 1
                s = data2[R-1]
 
                s = data2[L-1]
            L += 1
        L >>= 1; R >>= 1
     
for i in range(n):
    b.append([a[i],i])
b.sort()
for i in range(n):
    c = b[i]
    hidari = query(0,c[1])
    migi = query2(c[1],n)
        kore.append([a[hidari[1]]+c[0]+d*abs(c[1]-hidari[1]),c[1],hidari[1]])
        kore.append([a[migi[1]]+c[0]+d*abs(migi[1]-c[1]),c[1],migi[1]])
    update(c[1],c[0]+d*(n-c[1]),c[1])
    update2(c[1],c[0]+d*c[1],c[1])    
kore.sort()
for i,j,k in kore:
        ans += i
print(ans)