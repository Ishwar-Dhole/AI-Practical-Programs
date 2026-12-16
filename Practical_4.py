
# Group A - Assignment 4: Tower of Hanoi by State Space Search (BFS)

from collections import deque

pegs = ["A", "B", "C"]

start = ((3, 2, 1), (), ())
goal = ((), (), (3, 2, 1))

queue = deque([(start, [])])
visited = {start}

while queue:

    state, path = queue.popleft()

    if state == goal:
        print("Solution Found!")

        for number, move in enumerate(path, 1):
            print("Step", number, ":", move)

        print("Total Moves:", len(path))
        break

    for source in range(3):

        if not state[source]:
            continue

        for target in range(3):

            if source == target:
                continue

            disk = state[source][-1]

            if state[target] and state[target][-1] < disk:
                continue

            new_state = [list(rod) for rod in state]

            new_state[source].pop()
            new_state[target].append(disk)

            new_state = tuple(tuple(rod) for rod in new_state)

            if new_state not in visited:
                visited.add(new_state)

                move = f"Move disk {disk} from {pegs[source]} to {pegs[target]}"

                queue.append((new_state, path + [move]))


# ## A4: Tower of Hanoi using BFS

# *Idea:* treat each arrangement of disks as a state and search level by level.

# *Code:*
# - start and goal are tuples of three rods. The last item is the top disk.
# - The queue stores (state, moves so far).
# - All source and target pairs are tried. Empty sources and larger-on-smaller moves are rejected.
# - The state is converted to lists to change it, then back to tuples so it can go into visited.

# *Output:* 7 moves.

# *Viva:*
# - Minimum moves for n disks? 2ⁿ − 1, so 7 for 3 disks.
# - Total states? 3ⁿ = 27.
# - Why BFS? With equal move costs, it finds the fewest moves.
# - Why deque? popleft() is O(1), while list.pop(0) is O(n).
# - For 4 disks? Use (4, 3, 2, 1) in start and goal. It takes 15 moves.
