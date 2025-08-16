# credit: woo jia hao 

from collections import deque
from typing import List, Tuple, Optional

from collections import deque
from typing import List, Tuple, Optional

def topo_sort(num_nodes: int, edges: List[Tuple[int, int]]) -> Optional[List[int]]:
    """
    Kahn's algorithm for topological sorting of a Directed Acyclic Graph (DAG).
    
    Args:
    - num_nodes: Total number of nodes labeled from 0 to num_nodes-1.
    - edges: List of directed edges (u, v) representing an edge from u to v.
    
    Returns:
    - A list representing one valid topological order if the graph is a DAG.
    - None if the graph contains a cycle (not a DAG).
    """
    out_edges = [[] for _ in range(num_nodes)]  # adjacency list of outgoing edges
    indegree = [0] * num_nodes                   # indegree count for each node

    # Build graph and compute indegrees
    for u, v in edges:
        out_edges[u].append(v)
        indegree[v] += 1

    # Initialize queue with all nodes having zero indegree
    q = deque([node for node in range(num_nodes) if indegree[node] == 0])
    topo_order: List[int] = []

    # Process nodes with zero indegree, reducing indegrees of connected nodes
    while q:
        u = q.popleft()
        topo_order.append(u)
        for v in out_edges[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    # Check if topological ordering includes all nodes (no cycle)
    if len(topo_order) == num_nodes:
        return topo_order
    else:
        return None
