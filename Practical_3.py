#To implement A* Search in Python to solve a simple 8-puzzle problem using the Manhattan-distance heuristic.


# Group A - Assignment 3: A* Search for 8-Puzzle

import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    total = 0

    for i, tile in enumerate(state):
        if tile != 0:
            target = goal.index(tile)

            total += abs(i // 3 - target // 3) + abs(i % 3 - target % 3)

    return total

frontier = [(heuristic(start), 0, start)]

cost = {start: 0}
parent = {start: None}

while frontier:

    f, g, state = heapq.heappop(frontier)

    if g != cost[state]:
        continue

    if state == goal:
        break

    blank = state.index(0)
    r, c = divmod(blank, 3)

    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            nxt = nr * 3 + nc

            board = list(state)
            board[blank], board[nxt] = board[nxt], board[blank]

            neighbor = tuple(board)
            new_g = g + 1

            if new_g < cost.get(neighbor, float("inf")):
                cost[neighbor] = new_g
                parent[neighbor] = state

                heapq.heappush(
                    frontier,
                    (new_g + heuristic(neighbor), new_g, neighbor)
                )

if goal in parent:

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    print("Solution found! Moves:", len(path) - 1)

    for step, state in enumerate(path):
        print("Step", step)

        for i in range(0, 9, 3):
            print(*("_" if n == 0 else n for n in state[i:i + 3]))

else:
    print("No solution found.")


# ## A3: A* for the 8-puzzle

# *Idea:* expand the state with the lowest *f(n) = g(n) + h(n)*, where g is the cost so far and h is the estimated cost to the goal.

# *Code:*
# - A state is a tuple of 9 numbers, with 0 as the blank.
# - heuristic adds each tile's row and column distance from its goal position (Manhattan distance).
# - frontier is a priority queue (heapq) of (f, g, state).
# - cost stores the best g found for each state, and parent is used to rebuild the path.
# - Outdated queue entries are skipped. New states are made by swapping the blank with a neighbour.

# *Output:* 2 moves. At the start, tiles 5 and 8 are each 1 step away, so h = 2.

# *Viva:*
# - What is an admissible heuristic? One that never overestimates the true cost. Manhattan distance is admissible.
# - What is a consistent heuristic? h(n) ≤ step cost + h(next state). Manhattan distance is consistent too.
# - If h = 0? A* becomes uniform-cost search, which here behaves like BFS in terms of path length.
# - Another heuristic? Number of misplaced tiles. Manhattan is usually better informed.
# - Why tuples? They are immutable and hashable, so they can be dictionary keys.
# - Is every 8-puzzle solvable? No. With this goal, the number of inversions (ignoring the blank) must be even.
