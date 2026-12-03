# Breadth First Search
# BFS checks the closest cells first.

from collections import deque
from problem import get_neighbors, make_path

def bfs_search(maze, start, goal):
    queue = deque()
    queue.append(start)

    parent = {start: None}
    explored = []

    while len(queue) > 0:
        current = queue.popleft()
        explored.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        for next_cell in neighbors:
            if next_cell not in parent:
                parent[next_cell] = current
                queue.append(next_cell)

    path = make_path(parent, goal)

    return {
        "path": path,
        "explored": explored,
        "found": len(path) > 0,
        "algorithm": "BFS"
    }
