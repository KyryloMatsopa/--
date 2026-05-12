def dfs(maze, row, col, visited, solution_path):
    """
    DFS helper for maze solving.
    """

    rows = len(maze)
    cols = len(maze[0])

    # boundary check
    if row < 0 or col < 0 or row >= rows or col >= cols:
        return False

    # blocked or visited
    if maze[row][col] == 'X' or visited[row][col]:
        return False

    # mark visited
    visited[row][col] = True
    solution_path.append((row, col))

    # if exit found
    if maze[row][col] == 'E':
        return True

    # explore neighbors (4 directions)
    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    for dr, dc in directions:
        if dfs(maze, row + dr, col + dc, visited, solution_path):
            return True

    # backtrack
    solution_path.pop()
    return False


def solve_maze(maze):
    """
    Solve maze using DFS.
    """

    rows = len(maze)
    cols = len(maze[0])

    # find start
    start = None

    for i in range(rows):
        for j in range(cols):
            if maze[i][j] == 'S':
                start = (i, j)
                break

    if not start:
        return []

    visited = [[False for _ in range(cols)] for _ in range(rows)]
    solution_path = []

    dfs(maze, start[0], start[1], visited, solution_path)

    # if last cell is not exit -> no solution
    if not solution_path or maze[solution_path[-1][0]][solution_path[-1][1]] != 'E':
        return []

    return solution_path


# Example usage:
maze = [
    ['S', ' ', 'X', 'X', 'E'],
    ['X', ' ', ' ', 'X', ' '],
    ['X', 'X', ' ', ' ', ' '],
    [' ', 'X', 'X', 'X', ' '],
    [' ', ' ', ' ', ' ', ' ']
]

path = solve_maze(maze)

print("Solution Path:", path)