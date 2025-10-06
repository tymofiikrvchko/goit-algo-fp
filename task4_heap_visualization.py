
from __future__ import annotations
import uuid
from typing import List, Optional

try:
    import networkx as nx
    import matplotlib.pyplot as plt
except Exception as e:
    nx = None
    plt = None

class Node:
    def __init__(self, key, color="skyblue"):
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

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
    return graph

def draw_tree(tree_root: Node, title: str="Heap as tree"):
    if nx is None or plt is None:
        print("networkx/matplotlib недоступні — немає візуалізації.")
        return
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
    plt.figure(figsize=(8,5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2200, node_color=colors)
    plt.title(title)
    plt.tight_layout()
    plt.show()

def heap_array_to_tree(heap: List[int]) -> Optional[Node]:
    """Створюємо повне бінарне дерево з масивного подання купи (0‑index)."""
    if not heap: return None
    nodes = [Node(v) for v in heap]
    for i in range(len(heap)):
        li, ri = 2*i+1, 2*i+2
        if li < len(heap): nodes[i].left = nodes[li]
        if ri < len(heap): nodes[i].right = nodes[ri]
    return nodes[0]

if __name__ == "__main__":
    import heapq, random
    data = [random.randint(1, 99) for _ in range(12)]
    heapq.heapify(data)  # мін‑купа
    root = heap_array_to_tree(data)
    print("Масив купи:", data)
    if root:
        draw_tree(root, title="Min-heap (heapq)")
