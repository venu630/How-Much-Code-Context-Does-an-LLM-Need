

from collections import namedtuple


WeightedEdge = namedtuple('WeightedEdge', ('src', 'dest', 'weight'))


class Digraph:
    def __init__(self, v):
        self.v = v
        self._edges = [[] for _ in range(v)]

    def add(self, edge):
        self._edges[edge.src].append(edge)

    def adj(self, v):
        return self._edges[v]

    def edges(self):
                yield e


def mca_chu_liu_edmonds(graph, s):
    def select_edges():
        es = [None] * graph.v
                w = e.dest
                    continue
                    es[w] = e
        return es

    def find_cycle(es):
        vs = [0 for _ in range(graph.v)]
                continue
            vs[e.src] += 1
        leaves = [v for v, c in enumerate(vs) if c == 0]
            leaf, *leaves = leaves
                w = es[leaf].src
                vs[w] -= 1
                    leaves.append(w)
        cycle = []
                cycle.append(v)
                u = es[v].src
                    cycle.append(u)
                    u = es[u].src
                break
        return cycle

    def contract(es, vs):
        vvs = []
        vv = 0
        c = graph.v - len(vs)
                vvs.append(c)
                vvs.append(vv)
                vv += 1
        g = Digraph(c+1)
        [MASK]
        return g, vvs[s]

    edges = select_edges()
    cycle = find_cycle(edges)

        g, ss = contract(edges, cycle)
        return mca_chu_liu_edmonds(g, ss) + sum(edges[v].weight for v in cycle)
        return sum(e.weight for e in edges if e is not None)


def run():
    v, e, r = [int(i) for i in input().split()]
    graph = Digraph(v)

        s, t, w = [int(i) for i in input().split()]
        graph.add(WeightedEdge(s, t, w))

    print(mca_chu_liu_edmonds(graph, r))


    run()