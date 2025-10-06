
from __future__ import annotations
import argparse, uuid
from collections import deque
from typing import Optional, List, Dict, Tuple

try:
    import networkx as nx
    import matplotlib.pyplot as plt
except Exception:
    nx = None
    plt = None

class Node:
    def __init__(self, key, color="skyblue"):
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def build_sample_tree() -> Node:
    root = Node(0)
    root.left = Node(4); root.left.left = Node(5); root.left.right = Node(10)
    root.right = Node(1); root.right.left = Node(3)
    return root

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

def order_bfs(root: Node) -> List[Node]:
    q = deque([root])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        if u.left: q.append(u.left)
        if u.right: q.append(u.right)
    return order

def order_dfs(root: Node) -> List[Node]:
    st = [root]
    order = []
    while st:
        u = st.pop()
        order.append(u)
        # спочатку правий, щоб лівий вийшов першим
        if u.right: st.append(u.right)
        if u.left: st.append(u.left)
    return order

def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t

def rgb_to_hex(rgb: Tuple[int,int,int]) -> str:
    return '#%02x%02x%02x' % rgb

def gradient(n: int, start: Tuple[int,int,int]=(18,150,240), end: Tuple[int,int,int]=(220,240,255)) -> List[str]:
    if n <= 1: return [rgb_to_hex(start)]
    out = []
    for i in range(n):
        t = i/(n-1)
        r = int(lerp(start[0], end[0], t))
        g = int(lerp(start[1], end[1], t))
        b = int(lerp(start[2], end[2], t))
        out.append(rgb_to_hex((r,g,b)))
    return out

def colorize_by_order(root: Node, order: List[Node], title: str):
    if nx is None or plt is None:
        print("networkx/matplotlib недоступні — немає візуалізації.")
        return
    colors = gradient(len(order))
    # призначаємо кольори в порядку відвідування
    for idx, node in enumerate(order):
        node.color = colors[idx]
    # малюємо
    g = nx.DiGraph(); pos = {root.id: (0,0)}
    add_edges(g, root, pos)
    node_colors = [n[1]['color'] for n in g.nodes(data=True)]
    labels = {n[0]: n[1]['label'] for n in g.nodes(data=True)}
    plt.figure(figsize=(8,5))
    nx.draw(g, pos=pos, labels=labels, arrows=False, node_size=2200, node_color=node_colors)
    plt.title(title)
    plt.tight_layout()
    plt.show()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["bfs","dfs"], default="bfs")
    args = ap.parse_args()
    root = build_sample_tree()
    if args.mode == "bfs":
        order = order_bfs(root)
        colorize_by_order(root, order, "BFS: градієнт від темного до світлого")
    else:
        order = order_dfs(root)
        colorize_by_order(root, order, "DFS: градієнт від темного до світлого")

if __name__ == "__main__":
    main()
