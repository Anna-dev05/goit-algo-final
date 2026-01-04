import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    def __init__(self, key, color="#1a1a1a"):
        self.left = None
        self.right = None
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


def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)
    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}
    plt.figure(figsize=(9, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def gradient_colors(n: int):
    """
    Генерує n кольорів від темного до світлого (градація сірого).
    Повертає список hex-кольорів.
    """
    if n <= 1:
        return ["#222222"]
    colors = []
    for i in range(n):
        v = int(30 + (200 - 30) * (i / (n - 1)))  # 30..200
        colors.append(f"#{v:02x}{v:02x}{v:02x}")
    return colors


def bfs_order(root: Node):
    q = deque([root])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return order


def dfs_order(root: Node):
    stack = [root]
    order = []
    while stack:
        node = stack.pop()
        order.append(node)
        # right first so left is processed first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def apply_colors_and_show(root: Node, order, title: str):
    colors = gradient_colors(len(order))
    for node, c in zip(order, colors):
        node.color = c
        plt.title(title)
        draw_tree(root)


if __name__ == "__main__":
    # дерево для демонстрації
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    # BFS
    order_bfs = bfs_order(root)
    apply_colors_and_show(root, order_bfs, "BFS traversal visualization")

    # скинути кольори
    for n in order_bfs:
        n.color = "#1a1a1a"

    # DFS
    order_dfs = dfs_order(root)
    apply_colors_and_show(root, order_dfs, "DFS traversal visualization")
