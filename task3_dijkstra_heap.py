import heapq
from typing import Dict, List, Tuple


Graph = Dict[str, List[Tuple[str, int]]]


def dijkstra(graph: Graph, start: str) -> Dict[str, int]:
    dist = {v: float("inf") for v in graph}
    dist[start] = 0

    pq = [(0, start)]
    visited = set()

    while pq:
        cur_d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        for v, w in graph[u]:
            nd = cur_d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))

    return dist


if __name__ == "__main__":
    graph: Graph = {
        "A": [("B", 5), ("C", 2)],
        "B": [("A", 5), ("C", 1), ("D", 3)],
        "C": [("A", 2), ("B", 1), ("D", 7)],
        "D": [("B", 3), ("C", 7)],
    }
    print(dijkstra(graph, "A"))
