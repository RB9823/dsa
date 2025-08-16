# credit: woo jia hao 

import heapq
from typing import List, Tuple

def prim_mst_weight(n: int, edges: List[Tuple[int, int, int]]) -> int:
    """
    Prim's algorithm to find MST total weight in an undirected graph.
    - n: number of nodes, labeled from 0 to n-1
    - edges: list of tuples (u, v, w) representing undirected edges with weights w
    Returns the total weight of the MST or the reachable MST if the graph is disconnected.
    """
    # Build adjacency list: each node maps to list of (neighbor, weight)
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    visited = [False] * n
    min_heap = []
    total_weight = 0
    visited_count = 1
    
    # Start from node 0 (arbitrary choice)
    visited[0] = True
    for neighbor, weight in graph:
        heapq.heappush(min_heap, (weight, neighbor))
    
    # Process edges until all nodes visited or no edges left
    while min_heap and visited_count < n:
        weight, node = heapq.heappop(min_heap)
        if visited[node]:
            continue
        visited[node] = True
        visited_count += 1
        total_weight += weight
        # Add edges from the newly visited node
        for nxt, nxt_weight in graph[node]:
            if not visited[nxt]:
                heapq.heappush(min_heap, (nxt_weight, nxt))
    
    return total_weight
