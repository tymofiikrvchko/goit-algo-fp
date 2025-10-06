
from __future__ import annotations
import argparse, heapq
from typing import Dict, List, Tuple

class Graph:
    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self.adj: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, u: str, v: str, w: float) -> None:
        self.adj.setdefault(u, []).append((v, w))
        if not self.directed:
            self.adj.setdefault(v, []).append((u, w))
        else:
            self.adj.setdefault(v, [])

    def dijkstra(self, source: str):
        INF = float("inf")
        dist = {v: INF for v in self.adj}
        parent = {v: None for v in self.adj}
        dist[source] = 0.0

        heap = [(0.0, source)]
        while heap:
            d, u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            for v, w in self.adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    parent[v] = u
                    heapq.heappush(heap, (nd, v))
        return dist, parent

    def reconstruct_path(self, parent, t: str):
        path = []
        while t is not None:
            path.append(t)
            t = parent[t]
        return list(reversed(path))

def build_sample_graph() -> Graph:
    g = Graph(directed=False)
    edges = [
        ("A","B",4),("A","C",2),
        ("B","C",1),("B","D",5),
        ("C","D",8),("C","E",10),
        ("D","E",2),("D","Z",6),
        ("E","Z",3)
    ]
    for u,v,w in edges: g.add_edge(u,v,w)
    return g

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=str, default="A")
    ap.add_argument("--target", type=str, default="Z")
    args = ap.parse_args()

    g = build_sample_graph()
    dist, parent = g.dijkstra(args.source)
    path = g.reconstruct_path(parent, args.target)
    print("Найкоротші відстані від", args.source, ":", dist)
    print("Шлях до", args.target, ":", " -> ".join(path), "(довжина", dist[args.target], ")")

if __name__ == "__main__":
    main()
