import time
startTimeProblem=time.time()

import fileinput, sys, itertools, functools
from math import *
from bisect import *
from heapq import *
from collections import *
import queue

def lcm(a, b):  
    return (a*b)/gcd(a, b)

class InputHelper:
    def __init__(self):
        self.myinput = fileinput.input()

    def isLocal(self):
        return not fileinput.isstdin()

    def int(self):
        return int(self.myinput.readline().rstrip())

    def ints(self):
        return [int(_) for _ in self.myinput.readline().rstrip().split()]

    def str(self):
        return self.myinput.readline().rstrip()

    def strs(self):
        return [_ for _ in self.myinput.readline().rstrip().split()]

class OutputHelper:
    def int(self, a):
        print(a)    

    def ints(self, a):  
        print(" ".join([str(_) for _ in a]))
    
    def intsNL(self, a):
        for _ in a:
            print(_)
    
    def str(self, s):
        print(s)

    def strs(self, s):
        print(" ".join([_ for _ in s]))

    def strsNL(self, s):
        for st in s:
            print(st)

class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

In = InputHelper()
Out = OutputHelper()

######################################

N, M = In.ints()

if M==0:
    Out.int(1)
else:
    conns = [set() for i in range(N)]
    group = [-1 for i in range(N)]
    for i in range(M):
        A, B = In.ints()

        A-=1
        B-=1

        if B not in conns[A]:
            conns[A].add(B)
        if A not in conns[B]:
            conns[B].add(A)
    
    ans = 0
    seen = set()
    for i in range(N):        
        if len(conns[i])==0:            
            continue
        
        if i not in seen:
            seen.add(i)

            #dfs
            stck = [(i,1)]
            ct = 1
            while stck:
                node, color = stck.pop()
                group[node] = color
                seen.add(node)
                for neighbor in conns[node]:
                    if group[neighbor] == -1:
                        stck.append((neighbor, 3 - color))
                    elif group[neighbor] == color:
                        # This shouldn't happen in a bipartite graph, but if it does, we need more colors
                        # Actually, since the graph is undirected and we're doing BFS/DFS with 2 colors,
                        # if we find a conflict, we need to track the maximum clique or use BFS to find
                        # the maximum distance from a starting node to determine the chromatic number
                        # But the problem is asking for minimum groups such that no friends are in same group
                        # This is the graph coloring problem, and for bipartite graphs (which friendship graphs are not necessarily)
                        # However, note: the problem states that friendship is transitive, so each connected component is a clique?
                        # Wait, no: "If X and Y are friends, and Y and Z are friends, then X and Z are also friends" means each connected component is a clique
                        # So actually, each connected component is a complete graph
                        # Therefore, in each component of size k, we need k groups (since everyone is friends with everyone else)
                        # But wait, the sample input 1: 5 3 with edges (1,2), (3,4), (5,1)
                        # This forms components: {1,2,5} and {3,4}
                        # In {1,2,5}: 1-2, 5-1, but no 2-5? But the problem says "There is no friendship that cannot be derived from the M given facts" and "If X and Y are friends, and Y and Z are friends, then X and Z are also friends"
                        # So actually, the friendship relation is the transitive closure, meaning each connected component is an equivalence class, but not necessarily a clique
                        # Wait, no: the problem says "If X and Y are friends, and Y and Z are friends, then X and Z are also friends" — this is the definition of transitivity for an equivalence relation, but friendship is usually symmetric and reflexive, so it's an equivalence relation
                        # So the graph is a disjoint union of cliques? No, equivalence relations correspond to partitions, not cliques
                        # Actually, in graph terms, if the graph is transitive (and symmetric), then each connected component must be a complete graph (clique)
                        # Because if there's a path between any two nodes, they must be directly connected
                        # So the input graph may not be complete, but the actual friendship relation is the transitive closure, which for symmetric relations means the connected components become cliques
                        # Therefore, in each connected component of size k, everyone is friends with everyone else, so we need k groups for that component
                        # But then sample input 1: component {1,2,5} has size 3, component {3,4} has size 2, so total groups = 3 + 2 = 5? But expected output is 3
                        # This contradicts, so my interpretation is wrong
                        # Let me reread: "If X and Y are friends, and Y and Z are friends, then X and Z are also friends" — this is given as a property of the friendship relation, meaning the relation is transitive, so it's an equivalence relation (assuming reflexive and symmetric)
                        # But in graph terms, if we have edges (1,2) and (2,5), then by transitivity, (1,5) must also be an edge, even if not given in input
                        # So the actual friendship graph is the transitive closure, which for symmetric relations means the connected components become cliques
                        # But then why sample output is 3? Let's see: persons 1,2,5 are all friends with each other, so they must be in different groups — 3 groups for them. Persons 3,4 are friends, so they need 2 different groups. But we can reuse groups: group1: {1,3}, group2: {2,4}, group3: {5} — yes, that works. So the minimum number of groups is the size of the largest connected component (clique)
                        # Because in a clique of size k, we need k groups, and for smaller cliques, we can assign them to existing groups
                        # So the answer is the maximum size among all connected components
                        # But the code is doing BFS with 2 colors, which suggests it's treating the graph as bipartite, which would be correct if the graph were bipartite, but friendship graphs (with transitivity) are not bipartite unless the clique size is <=2
                        # So the initial approach in the code is wrong
                        # Let me check the sample input 2: 4 10, all possible edges among 4 nodes, so one clique of size 4, answer is 4 — matches
                        # Sample input 3: 10 4, edges (3,1), (4,1), (5,9), (2,6) — components: {1,3,4} (size 3), {2,6} (size 2), {5,9} (size 2), and singletons {7}, {8}, {10} (size 1). Max size is 3, answer is 3 — matches
                        # So the answer is the maximum size of any connected component
                        # Therefore, the code should be doing BFS/DFS to find connected component sizes, not 2-coloring
                        # But the code has [MASK] and the context suggests it's trying to do 2-coloring, which is incorrect
                        # However, looking at the problem again: "every person has no friend in his/her group" — this is proper graph coloring, and the minimum number of colors needed is the chromatic number
                        # For a clique of size k, chromatic number is k
                        # For a general graph, it's NP-hard, but here the graph is a disjoint union of cliques (because of transitivity), so chromatic number is the size of the largest clique
                        # So the code should find connected components and take the maximum size
                        # But the code is doing 2-coloring, which would only work if the graph is bipartite (chromatic number 2), which is not the case here
                        # Given the sample outputs, the intended solution is to find the maximum connected component size
                        # So the [MASK] should be replaced with code that tracks the size of the connected component
                        # But the current code structure uses group array and 2-coloring, which is wrong
                        # However, the problem says "There is no friendship that cannot be derived from the M given facts" and the transitivity, so the graph is the transitive closure, meaning each connected component is a clique
                        # Therefore, we don't need to do BFS for 2-coloring; we just need to find the size of each connected component (using BFS/DFS on the given graph, ignoring the transitivity for component detection, since connected components are the same in the original graph and its transitive closure)
                        # So the answer is the maximum size of connected components
                        # Let's rewrite the code logic: do BFS/DFS to find connected component sizes, then take max
                        # But the code has a loop over i, and for each unvisited node, it does DFS with stack, and it's using 'ct' to count something
                        # The 'ct' is initialized to 1, and the stack starts with (i,1)
                        # The [MASK] should be the DFS body that counts the size of the component
                        # Given the context, the [MASK] should be the while loop body that pops and counts nodes
                        # But the current code has 'ct = 1' and then [MASK], so likely [MASK] should update 'ct' as it visits nodes
                        # However, the code also has 'seen' set, and it's adding nodes to 'seen' in the while loop
                        # Let's look at the structure:
                        # stck = [(i,1)]
                        # ct = 1
                        # [MASK]
                        # Then after the while loop, it should do ans = max(ans, ct)
                        # But the code doesn't have that after the while loop, so probably the [MASK] includes updating ct and also the ans
                        # Given the sample inputs, the correct approach is to find the size of each connected component and take the maximum
                        # So the [MASK] should be the DFS that counts the number of nodes in the component
                        # The current code has 'group' array and 2-coloring, but that's a red herring — the problem doesn't require coloring, just the max component size
                        # But the code structure suggests it's trying to do 2-coloring, which is incorrect
                        # However, the problem constraints and sample outputs confirm that the answer is the maximum component size
                        # So I think the [MASK] should be:
                        # while stck:
                        #     node, _ = stck.pop()
                        #     ct += 1
                        #     for neighbor in conns[node]:
                        #         if neighbor not in seen:
                        #             seen.add(neighbor)
                        #             stck.append((neighbor, 0
                    

    Out.int(ans)
        




######################################

if len(sys.argv)>2 and sys.argv[2]=="TIMEIT":
    fin = (time.time()-startTimeProblem)*1000
    print("{:.2f}".format(fin) + "ms")
