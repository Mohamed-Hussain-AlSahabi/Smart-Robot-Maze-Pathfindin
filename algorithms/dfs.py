# Depth First Search
# DFS follows one direction as far as it can, then goes back.

from problem import get_neighbors, make_path

def dfs_search(maze, start, goal):
    stack = [start]

    parent = {start: None}
    explored = []

    while len(stack) > 0:
        current = stack.pop()
        explored.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        # Reverse the list to keep movement order clear.
        neighbors.reverse()

        for next_cell in neighbors:
            if next_cell not in parent:
                parent[next_cell] = current
                stack.append(next_cell)

    path = make_path(parent, goal)

    return {
        "path": path,
        "explored": explored,
        "found": len(path) > 0,
        "algorithm": "DFS"
    }
