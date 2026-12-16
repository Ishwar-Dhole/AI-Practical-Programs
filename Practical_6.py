
# Group B - Assignment 2: Maze Solving using DFS

maze = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]

rows, cols = len(maze), len(maze[0])

visited = set()
path = []

def dfs(row, col):

    if not (0 <= row < rows and 0 <= col < cols):
        return False

    if maze[row][col] == "#" or (row, col) in visited:
        return False

    visited.add((row, col))
    path.append((row, col))

    print("Visiting:", (row, col))

    if maze[row][col] == "G":
        return True

    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:

        if dfs(row + dr, col + dc):
            return True

    print("Backtracking from:", (row, col))

    path.pop()

    return False

if dfs(0, 0):

    print("Path found:", path)
    print("Total moves:", len(path) - 1)

    for row, col in path:
        if maze[row][col] == ".":
            maze[row][col] = "*"

    print("Final maze:")

    for row in maze:
        print(" ".join(row))

else:
    print("No path found.")


# ## B2: Maze solving using DFS

# *Idea:* go as deep as possible, then backtrack.

# *Code:*
# - dfs(row, col) returns False for outside the maze, a wall or a visited cell.
# - Otherwise it records the cell, and returns True if it is G.
# - It calls itself on the four neighbours. If all fail, it removes the cell from path.

# *Output:* the same exploration order as A2, ending in a 6-move path.

# *Viva:*
# - Data structure? A stack, here the recursion call stack.
# - Is DFS optimal? No. The path here happens to be shortest, but that is not guaranteed.
# - Is it complete? Yes on a finite grid with a visited set. It can fail on infinite spaces.
# - Why visited? To avoid loops.
# - Space complexity? O(bm) for tree search, where m is maximum depth. With a visited set it can grow to O(V).
