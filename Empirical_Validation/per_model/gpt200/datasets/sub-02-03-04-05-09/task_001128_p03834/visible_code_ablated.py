    input()

    a, b, c = map(int, input().split())
    ABC.append((a, b, c))


from collections import deque, namedtuple




  return Edge(start, end, cost)


        wrong_edges = [i for i in edges if len(i) not in [2, 3]]
            raise ValueError('Wrong edges data: {}'.format(wrong_edges))

        self.edges = [make_edge(*edge) for edge in edges]

    @property
        return set(
            sum(
                ([edge.start, edge.end] for edge in self.edges), []
            )
        )

            node_pairs = [[n1, n2], [n2, n1]]
            node_pairs = [[n1, n2]]
        return node_pairs

        node_pairs = self.get_node_pairs(n1, n2, both_ends)
        edges = self.edges[:]
                self.edges.remove(edge)

        node_pairs = self.get_node_pairs(n1, n2, both_ends)
                return ValueError('Edge {} {} already exists'.format(n1, n2))

        self.edges.append(Edge(start=n1, end=n2, cost=cost))
            self.edges.append(Edge(start=n2, end=n1, cost=cost))

    @property
        neighbours = {vertex: set() for vertex in self.vertices}
            neighbours[edge.start].add((edge.end, edge.cost))

        return neighbours

        assert source in self.vertices, 'Such source node doesn\'t exist'
        distances = {vertex: inf for vertex in self.vertices}
        previous_vertices = {
            vertex: None for vertex in self.vertices
        }
        distances[source] = 0
        vertices = self.vertices.copy()

        [MASK]

        path, current_vertex = deque(), dest
            path.appendleft(current_vertex)
            current_vertex = previous_vertices[current_vertex]
            path.appendleft(current_vertex)
        return path


        shortest = graph.dijkstra(a, b)
        shortest = list(shortest)
        print(shortest)
            x, y = min(x, y), max(x, y)
            shotest_set.add((x,y))

print(len(edges) - len(shotest_set))