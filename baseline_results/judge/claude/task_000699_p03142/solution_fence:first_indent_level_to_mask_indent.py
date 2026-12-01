# Python program to print topological sorting of a DAG
from collections import defaultdict
import numpy as np

i = [int(each) for each in input().split()]
n, m = i[0], i[1]

edges = []
for i in range(n - 1 + m):
    st = [int(each) - 1 for each in input().split()]
    edges.append((st[0], st[1]))

# 根を見つける

nodes = [0 for each in range(n)]

for edge in edges:
    print('edge:', edge)
    nodes[edge[1]] += 1

root_node = np.argmin(edges)


# Class to represent a graph
class Graph:
    def __init__(self, vertices):
        self.graph = defaultdict(list)  # dictionary containing adjacency List
        self.V = vertices  # No. of vertices

    # function to add an edge to graph
    def add_edge(self, u: int, v: int):
        """
        Add edge

        :param u: parent
        :param v: child
        :return:  None
        """
        self.graph[str(u)].append(v)

    def add_edge(self, t: tuple):
        """
        Add edge

        :param t: edge()
        :return: None
        """
        self.graph[str(t[0])].append(t[1])

    # A recursive function used by topologicalSort
    def topological_sort_util(self, v, visited, stack):

        # Mark the current node as visited.
        visited[v] = True

        # Recur for all the vertices adjacent to this vertex
        for i in self.graph[v]:
            if visited[i] is False:
                self.topological_sort_util(i, visited, stack)

            # Push current vertex to stack which stores result
        stack.insert(0, v)

    # The function to do Topological Sort. It uses recursive
    # topologicalSortUtil()
    def topological_sort(self) -> list:
        # Mark all the vertices as not visited
        visited = [False] * self.V
        stack = []

        # Call the recursive helper function to store Topological
        # Sort starting from all vertices one by one
        for i in range(self.V):
            if visited[i] is False:
                self.topological_sort_util(i, visited, stack)

            # Print contents of stack
        print(stack)
        return stack

    def show_graph(self):
        for key in self.graph:
            print(key)
            for value in self.graph[key]:
                print(f'\t -> {value}')

    def is_parent(self, parent, child):
        return child in self.graph.get(str(parent), [])


g = Graph(n)
for edge in edges:
    g.add_edge(edge)

sorted_nodes = g.topological_sort()

# This code is contributed by Neelam Yadav

result = []
for node in range(n):
    if node == sorted_nodes[0]:
        result.append(0)
    else:
        # Find the parent: among all nodes with edge to 'node', pick the one latest in topological order
        candidates = [edge[0] for edge in edges if edge[1] == node]
        # The true parent is the one with the highest index in sorted_nodes (closest in topological order)
        parent = max(candidates, key=lambda x: sorted_nodes.index(x))
        result.append(parent + 1)

for r in result:
    print(r)
