import heapq

def dijkstra(matrix, start):
    """
    Dijkstra's algorithm on a grid, where matrix[r][c] is the cost to enter cell (r, c).
    :param matrix: 2D grid of non-negative numbers
    :param start: tuple (r, c) indicating the source cell
    :return: 2D dist array with shortest distance from start to each cell
    """
    if not matrix:
        return []
    
    ROWS, COLS = len(matrix), len(matrix[0])
    DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    dist = [[float('inf')] * COLS for _ in range(ROWS)]
    sr, sc = start
    dist[sr][sc] = matrix[sr][sc]
    pq = [(dist[sr][sc], sr, sc)]  # (cost, row, col)

    while pq:
        curr_cost, r, c = heapq.heappop(pq)
        if curr_cost > dist[r][c]:
            continue
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                new_cost = curr_cost + matrix[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    return dist


# with a adjacency list, so a graph
def djiksta(adj_list, start_node):
    dist = {node:float('inf') for node in adj_list}
    dist[start_node] = 0
    pq = [(0, start_node)]
    
    while pq:
        curr_dist, curr_node = heapq.heapop(pq)
        if curr_dist > dist[curr_node]:
            continue
        for next_node, weight in adj_list[curr_node]:
            distance = curr_dist + weight
            if distance < dist[next_node]:
                dist[next_node] = distance
                heapq.heappush(pq, (distance, next_node))
    return dist
