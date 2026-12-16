#To implement a model-based intelligent agent that navigates a grid with obstacles using an internal representation of explored locations.

# The actual world (known to the environment, not initially to the agent)
world = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]
start, goal = (0, 0), (3, 3)
position = start                    # Current position (internal state)
visited = {start}                   # Remember places already visited
known = {start: "Free"}            # Remember sensed free/blocked cells
route = [start]                     # Stack for moving and backtracking
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up
 
while route:
    if position == goal:            # Stop when the goal is reached
        print("Goal reached!")
        break
    next_position = None
    for dr, dc in moves:            # Sense neighboring cells
        nr, nc = position[0] + dr, position[1] + dc
        if not (0 <= nr < 4 and 0 <= nc < 4):
            continue                # Outside the grid
        neighbor = (nr, nc)
        if neighbor not in known:   # Update the agent's internal map
            known[neighbor] = "Blocked" if world[nr][nc] == "#" else "Free"
        if known[neighbor] == "Free" and neighbor not in visited:
            next_position = neighbor
            break                   # Choose the first valid unvisited cell
 
    if next_position is not None:
        position = next_position    # Move to the chosen cell
        visited.add(position)       # Update internal memory
        route.append(position)
        print("Move to:", position)
    elif len(route) > 1:
        route.pop()                 # A dead end: backtrack one cell
        position = route[-1]
        print("Backtrack to:", position)
    else:
        print("Goal cannot be reached.")
        break
 
if position == goal:
    print("Final path:", route)
    print("Total moves in final path:", len(route) - 1)
print("Known blocked cells:", sorted(p for p in known if known[p] == "Blocked"))


# ## A2: Model-based grid navigation

# *Idea:* the agent builds an internal map as it senses, and remembers where it has been.

# *Code:*
# - world is the real grid. known is the agent's map, visited holds explored cells and route is a stack.
# - It checks neighbours in the order Right, Down, Left, Up, and takes the first free, unvisited one.
# - At a dead end it pops the stack (backtracks).

# *Output:* it goes right, reaches a dead end at (1,3), backtracks to the start, then goes down and reaches the goal. The final path has 6 moves.

# *Viva:*
# - Model-based vs simple reflex? Model-based keeps internal state.
# - Which search does this resemble? Depth-first search with backtracking.
# - Why is blocked cell (3,0) not listed? It was never sensed. At (2,0) the agent found (2,1) first and stopped checking.
# - Does it guarantee the shortest path? No.
