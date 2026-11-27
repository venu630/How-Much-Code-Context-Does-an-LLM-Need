import heapq
import collections
import heapq
def input_as_int():
    return list(map(int,input().split()))


def get_comb(n):  

      
                  
    for i in range(n + 1):
        for j in range(i + 1):
            if  i >= j:
                      

    return com


def get_fact(n):
      
      
    for i in range(1, n + 1):
          
        fac.append(temp)
    return fac

def prime_method(graph):
      
      
         
      
    for temp in start:
        heapq.heappush(edges,temp)
      
      
    while len(edges) != 0:
          
        if went[minedge[1]]:
            continue
          
        for temp in graph[v]:
            if not went[temp[1]]: 
                heapq.heappush(edges,temp)
          
          
    return cost

def get_graph():
      input()
          




  input()
   input()     

cities.sort(key = lambda x:x[0][0])
for city1,city2 in zip(s1,s2):
      
      
    graph[no1].append([abs(  ),no2])
    graph[no2].append([abs(  ),no1])
cities.sort(key =lambda x:x[0][1])
for city1,city2 in zip(s1,s2):
      
      
    graph[no1].append([abs(  ),no2])
    graph[no2].append([abs(  ),no1])


for temp in start:
    heapq.heappush(edges,temp)
[MASK]


print(prime_method(graph))