from collections import deque

# with a matrix / grid
def bfs(matrix):

    if not matrix:
        return []
    
    ROWS = len(matrix)
    COLS = len(matrix[0])
    DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

    visited = set()

    def traverse(r, c):
        queue = deque([(r, c)])
        while queue:
            curr_row, curr_col = queue.popleft()
            if (curr_row, curr_col) not in visited:
                visited.add((curr_row, curr_col))
                for dr, dc in DIRECTIONS:
                    next_row, next_col = curr_row + dr, curr_col + dc
                    if 0 <=  next_row <  ROWS and 0 <= next_col < COLS:
                        queue.append((next_row, next_col))
        
    for row in range(ROWS):
        for col in range(COLS):
            traverse(row, col)

# with a adjacency list, so a graph
def bfs_graph(adj_list, start_node):
    visited = set()
    queue = deque([start_node])
    
    while queue:
        curr_node = queue.popleft()
        if curr_node not in visited:
            visited.add(curr_node)
            for next_node in adj_list[curr_node]:
                if next_node not in visited:
                    queue.append(next_node)
    
    return visited
