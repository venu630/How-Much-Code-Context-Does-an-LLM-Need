# ... 



class Dinic():
    #Dinic法,O(|E||V|**2) ※但し、実際にはもっと高速な動作

# ... 






    def max_flow(self, s, t):
        flow = 0
        [MASK]

"""素因数分解"""

# ... 



def lcm(a,b):
    return (a//gcd(a,b)*b)
while True:
    m,n = map(int,readline().split())
    if m == 0 and n == 0:
        break

    network = Dinic(m+n+2)
    source = 0
    sink = m+n+1
    blue = []
    red = []
    while len(blue) < m:
        blue += list(map(int,readline().split()))
    while len(red) < n:
        red += list(map(int,readline().split()))
    
    for i in range(m):
        for j in range(n):
            if gcd(blue[i],red[j]) > 1:
                network.add_edge(i+1,m+j+1,1)
    for i in range(m):
        network.add_edge(source,i+1,1)
    for i in range(n):
        network.add_edge(m+i+1,sink,1)
    print(network.max_flow(source,sink))