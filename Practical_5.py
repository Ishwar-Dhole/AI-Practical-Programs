
# Group B - Assignment 1: Robot Path Planning using BFS

from collections import deque

grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"]
]

start, goal = (0, 0), (3, 3)

queue = deque([[start]])
visited = {start}

moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

solution = None

while queue:

    path = queue.popleft()

    row, col = path[-1]

    if (row, col) == goal:
        solution = path
        break

    for dr, dc in moves:

        nr, nc = row + dr, col + dc

        if 0 <= nr < 4 and 0 <= nc < 4:

            if grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(path + [(nr, nc)])

if solution is not None:

    print("Shortest path:", solution)
    print("Total moves:", len(solution) - 1)

    for r, c in solution:
        if grid[r][c] == ".":
            grid[r][c] = "*"

    print("Path on grid:")

    for row in grid:
        print(" ".join(row))

else:
    print("No path found.")


# ## B1: Robot path planning using BFS

# *Idea:* find the shortest path by exploring all cells 1 step away, then 2 steps, and so on.

# *Code:*
# - The queue holds whole paths, and path[-1] is the current cell.
# - A neighbour is added if it is inside the grid, not # and not visited.
# - It is marked visited when added, so it is never queued twice.
# - The path is drawn with *, keeping S and G.

# *Output:* a shortest path of 6 moves.

# *Viva:*
# - Data structure? A queue (FIFO).
# - Is BFS informed? No, it is uninformed and uses no heuristic.
# - When is BFS optimal? When all step costs are equal.
# - Complexity? O(b^d) time and space for branching factor b and depth d. On a graph, O(V + E).
# - Main drawback? High memory use.