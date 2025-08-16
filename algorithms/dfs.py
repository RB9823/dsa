# with a matrix / grid
def dfs(matrix):

    if not matrix:
        return []
    
    ROWS = len(matrix)
    COLS = len(matrix[0])
    DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

    visited = set()

    def traverse(r, c):
        stack = [(r, c)]
        while stack:
            curr_row, curr_col = stack.pop()
            if (curr_row, curr_col) not in visited:
                visited.add((curr_row, curr_col))
                for dr, dc in DIRECTIONS:
                    next_row, next_col = curr_row + dr, curr_col + dc
                    if 0 <=  next_row <  ROWS and 0 <= next_col < COLS:
                        stack.append((next_row, next_col))
        
    for row in range(ROWS):
        for col in range(COLS):
            traverse(row, col)

# with a adjacency list, so a graph
def dfs_graph(adj_list, start_node):
    visited = set()
    stack = [start_node]
    
    while stack:
        curr_node = stack.pop()
        if curr_node not in visited:
            visited.add(curr_node)
            for next_node in adj_list[curr_node]:
                if next_node not in visited:
                    stack.append(next_node)
    
    return visited
