from collections import deque


def is_valid(cell, grid):
    """
    Check if cell is valid and not blocked.
    """

    r, c = cell
    rows = len(grid)
    cols = len(grid[0])

    if 0 <= r < rows and 0 <= c < cols and grid[r][c] != 'X':
        return True

    return False


def get_neighbors(cell, grid):
    """
    Return valid соседні клітини (4-directional movement).
    """

    r, c = cell

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        new_cell = (r + dr, c + dc)
        if is_valid(new_cell, grid):
            neighbors.append(new_cell)

    return neighbors


def find_shortest_path(grid, start, target):
    """
    BFS shortest path.
    """

    queue = deque()
    queue.append(start)

    visited = set()
    visited.add(start)

    parent = {}

    while queue:
        current = queue.popleft()

        if current == target:
            break

        for neighbor in get_neighbors(current, grid):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    # reconstruct path
    if target not in parent and start != target:
        return []

    path = []
    node = target

    while node != start:
        path.append(node)
        node = parent.get(node, start)

        if node == start:
            path.append(start)
            break

    path.reverse()

    return path


# Example usage:
grid = [
    ['S', ' ', ' ', ' ', ' '],
    ['X', 'X', ' ', ' ', 'E'],
    [' ', ' ', 'X', ' ', ' '],
    ['X', 'X', ' ', 'X', ' '],
    [' ', ' ', ' ', ' ', ' ']
]

start_point = (0, 0)
end_point = (1, 4)

shortest_path = find_shortest_path(grid, start_point, end_point)

print("Shortest Path:", shortest_path)