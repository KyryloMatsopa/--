def search_word(grid, word):
    """
    Search for a word in all 8 directions.
    """

    rows = len(grid)
    cols = len(grid[0])

    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1)
    ]

    def is_valid(x, y):
        return 0 <= x < rows and 0 <= y < cols

    def dfs(x, y, idx, dx, dy):
        if idx == len(word):
            return True

        if not is_valid(x, y):
            return False

        if grid[x][y] != word[idx]:
            return False

        return dfs(x + dx, y + dy, idx + 1, dx, dy)

    # try each cell as starting point
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == word[0]:
                for dx, dy in directions:
                    if dfs(i, j, 0, dx, dy):
                        return True

    return False


def find_words(grid, words):
    """
    Find all words in grid.
    """

    result = []

    for word in words:
        if search_word(grid, word):
            result.append(word)

    return result


# Example usage:
grid = [
    ['A', 'B', 'C', 'D'],
    ['E', 'F', 'G', 'O'],
    ['I', 'J', 'K', 'G'],
    ['M', 'N', 'H', 'P']
]

word_list = ["HELLO", "WORLD", "HI", "FOOD", "DOG", "GOD"]

found_words = find_words(grid, word_list)

print("Found words:", found_words)