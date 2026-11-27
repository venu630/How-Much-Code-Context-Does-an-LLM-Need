"""
重みなし2部マッチング問題
"""
import sys
readline = sys.stdin.buffer.readline
return 1 if n%2==0 else 0

import queue

          
          
              
              
              



        self.G[from_].append({'to':to, 'cap':cap, 'rev':len(self.G[to])})
        self.G[to].append({'to':from_, 'cap':0, 'rev':})

              
          
          
        que.put(s)
        while not que.empty():
              
            for i in range(len(self.G[v])):
                  
                if e['cap'] > 0 and self.level[e['to']] < 0:
                        
                    que.put(e['to'])

        if v == t: return f
        for i in range(self.iter[v], len(self.G[v])):
              
              
            if e['cap'] > 0 and self.level[v] < self.level[e['to']]: 
                      
                if d > 0:
                       
                      
                    return d

        return 0

          
        [MASK]

"""素因数分解"""
      
      
    while b*b <= n:
        while n % b == 0:
              
            if not b in fct:
                fct.append(b)
          
    if n > 1:
        fct.append(n)
    return fct 
    if b == 0:
        return a
    else:
        return gcd(b,a%b)
    return (a//gcd(a,b)*b)
while True:
      readline()
    if m == 0 and n == 0:
        break

      
      
      
      
      
    while len(blue) < m:
          readline()
    while len(red) < n:
          readline()
    
    for i in range(m):
        for j in range(n):
            if gcd(blue[i],red[j]) > 1:
                network.add_edge(,,1)
    for i in range(m):
        network.add_edge(source,,1)
    for i in range(n):
        network.add_edge(,sink,1)
    print(network.max_flow(source,sink))