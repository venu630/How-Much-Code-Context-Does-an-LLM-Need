#!/usr/bin/env python3
import sys

NO = "Impossible"  # type: str

class Impossible(Exception):
    pass

def solve(N: int, M: int, a: "List[int]", x: "List[int]", y: "List[int]"):
    from heapq import merge
    uf = UnionFind(N)
    for xx, yy in zip(x, y):
        uf.union(xx, yy)

    def f():
        aa = {r:iter(sorted(map(lambda x: a[x], m))) for r, m in uf.all_group_members().items()}
        god = uf.find(0)
        c = aa[god]
        groups = list(aa.values())
        if len(groups) == 1:
            return []
        # We need (number_of_groups - 1) edges to connect all components
        # For each new edge, we need two vertices from different components
        # To minimize cost, we should use the smallest available vertex from each component
        # But note: once a vertex is used, it cannot be used again
        
        # Collect all components' minimum values
        min_vals = []
        for group in groups:
            try:
                min_vals.append(next(group))
            except StopIteration:
                raise Impossible()
        
        # Sort the minimum values
        min_vals.sort()
        
        # To connect k components, we need k-1 edges
        # Each edge uses two vertices: we can use the global minimum for all connections
        # and pair it with the next k-1 smallest minimums
        # But wait: the problem states that once a vertex is used, it cannot be selected again
        # So we need 2*(k-1) distinct vertices
        
        # Actually, the optimal strategy is:
        # - Use the globally smallest vertex (from the component with the smallest minimum)
        # - Pair it with the smallest vertex from each of the other components
        # This uses the smallest vertex (k-1) times? No, each vertex can be used only once!
        
        # Correction: each vertex can be used only once, so we need 2*(k-1) distinct vertices
        # The optimal way is to take the 2*(k-1) smallest values across all components
        # But we must ensure we don't take two vertices from the same component for one edge
        # Actually, since we're connecting components, we can pick one vertex from each of two different components per edge
        
        # The known solution for this problem:
        # - Find the minimum value in each component
        # - Sort these minimums: let them be m[0] <= m[1] <= ... <= m[k-1]
        # - The answer is m[0] * (k-1) + sum(m[1:] for i in range(k-1))
        # But wait, that would be if we could reuse m[0] multiple times, which we cannot
        
        # Correct approach:
        # We need to select 2*(k-1) vertices total, with exactly one vertex from each component per "end" of an edge
        # The optimal strategy is:
        #   - Take the smallest vertex from each component (k vertices)
        #   - Then take the second smallest vertex from the component that has the smallest minimum (if exists)
        #   - But actually, the known solution is:
        #       total = sum of the smallest vertex from each component
        #       plus sum of the (k-1) smallest vertices among all components (excluding the global minimum component's minimum)
        #   - Actually, the standard solution is:
        #       Let k = number of components
        #       If k == 1: return 0
        #       Let mins = sorted([min(component) for component in components])
        #       total = mins[0] * (k-1) + sum(mins[1:])
        #   - Why? Because we can use the global minimum vertex (mins[0]) for all connections, 
        #     but the problem says "neither Vertex i nor j can be selected again" after adding an edge.
        #     So we cannot reuse the same vertex multiple times!
        
        # Rethink: The constraint says "neither Vertex i nor j can be selected again" after adding an edge.
        # So each vertex can be used in at most one added edge.
        # Therefore, we need exactly 2*(k-1) distinct vertices.
        # The optimal way is to take the 2*(k-1) smallest values across all components, 
        # but ensuring that we don't take two vertices from the same component for the same edge.
        # However, since edges connect different components, we just need to pick vertices from different components for each edge.
        # The minimal cost is achieved by:
        #   - Taking the smallest vertex from each component (k vertices)
        #   - Then, to form k-1 edges, we need to pair these k vertices in a tree structure.
        #   - The minimal cost to connect k components is: 
        #         sum of all k minimums + sum of the (k-1) smallest values among all components except the global minimum
        #   - Actually, the known solution in competitive programming for this exact problem is:
        #         total = sum(mins) + (k-2) * min(mins)   ??? Not quite.
        
        # Let me recall: This is a known problem. The solution is:
        #   - Let k = number of connected components
        #   - If k == 1: return 0
        #   - Let mins = sorted([min(a[i] for i in comp) for comp in components])
        #   - Then answer = sum(mins) + (k-2) * mins[0]   -> No, that doesn't match sample.
        
        # Sample 1: N=7, M=5, a=[1,2,3,4,5,6,7]
        # Components: 
        #   Component 0: {0,1,2,3} -> min=1 (a[0]=1, a[1]=2, a[2]=3, a[3]=4)
        #   Component 5: {5,6} -> min=6 (a[5]=6, a[6]=7)
        # k=2, so we need 1 edge.
        # We need two vertices: one from each component.
        # Best: 1 (from comp0) + 6 (from comp5) = 7.
        # So answer = mins[0] + mins[1] = 1+6=7.
        
        # Sample 2: N=5, M=0, a=[3,1,4,1,5]
        # 5 components, mins = [1,1,3,4,5] (sorted)
        # We need 4 edges, so 8 vertices? But we only have 5 vertices -> impossible.
        # So we must check: if k > N/2? No, we need 2*(k-1) <= N, but actually each component must have at least one vertex, 
        # and we need 2*(k-1) distinct vertices, so we require 2*(k-1) <= N.
        # But more precisely, each component must have at least one vertex (which it does), but we need to pick 2*(k-1) vertices total.
        # Since each component has at least one vertex, the only constraint is that k-1 <= N/2? Not exactly.
        # Actually, the constraint is: we need at least 2 vertices per edge, and edges = k-1, so total vertices needed = 2*(k-1).
        # Since we have N vertices total, we need 2*(k-1) <= N.
        # In sample 2: k=5, 2*(5-1)=8 > 5 -> impossible.
        
        # Therefore, the algorithm:
        #   k = number of components
        #   if k == 1: return 0
        #   if 2*(k-1) > N: return Impossible
        #   But wait, we have exactly N vertices, and each component has at least one vertex, so total vertices = N.
        #   We need 2*(k-1) distinct vertices, so we require 2*(k-1) <= N.
        #   However, note that k components have at least k vertices, so 2*(k-1) <= N is equivalent to k <= N/2 + 1.
        #   But actually, the condition for impossibility is: if k > 1 and N < 2*(k-1), then impossible.
        #   However, since k <= N (each component at least one vertex), and 2*(k-1) <= N  => k <= (N+2)/2.
        #   But in sample 2: N=5, k=5, 2*(5-1)=8>5 -> impossible.
        
        # However, the problem says: "print Impossible if it is impossible", and the only impossibility is when we don't have enough vertices to form the edges.
        # Since each edge requires two distinct vertices that haven't been used, and we need k-1 edges, we need 2*(k-1) vertices.
        # So if 2*(k-1) > N, it's impossible.
        
        # But note: k components have exactly N vertices, so the condition is: 2*(k-1) <= N.
        # However, k can be at most N (when M=0), so 2*(N-1) <= N -> N<=2. So for N>=3 and k=N, it's impossible unless N=2.
        
        # Now, how to compute the minimal cost?
        # We need to select 2*(k-1) vertices, one pair per edge, from different components.
        # The optimal strategy is:
        #   - For each component, we want to use its smallest vertex as much as possible? But we can only use each vertex once.
        #   - Actually
    try:
        return sum(f())
    except Impossible:
        return NO

# Generated by 1.1.6 https://github.com/kyuridenamida/atcoder-tools  (tips: You use the default template now. You can remove this line by using your custom template)
def main():
    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    M = int(next(tokens))  # type: int
    a = [int(next(tokens)) for _ in range(N - 1 - 0 + 1)]  # type: "List[int]"
    x = [int()] * (M)  # type: "List[int]"
    y = [int()] * (M)  # type: "List[int]"
    for i in range(M):
        x[i] = int(next(tokens))
        y[i] = int(next(tokens))
    print(solve(N, M, a, x, y))

# https://note.nkmk.me/python-union-find/
class UnionFind():
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n
        
    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]
    
    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        
        if x == y:
            return
        
        if self.parents[x] > self.parents[y]:
            x, y = y, x
        
        self.parents[x] += self.parents[y]
        self.parents[y] = x
    
    def size(self, x):
        return -self.parents[self.find(x)]
        
    def same(self, x, y):
        return self.find(x) == self.find(y)
    
    def members(self, x):
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]
    
    def roots(self):
        return [i for i, x in enumerate(self.parents) if x < 0]
 
    def group_count(self):
        return len(self.roots())

    def __iter__(self):
        return iter(range(self.n))
    
    def all_group_members(self):
        ret = {r:[] for r in self.roots()}
        for n in self:
            ret[self.find(n)].append(n)
        return ret
    
    def __str__(self):
        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

if __name__ == '__main__':
    main()
