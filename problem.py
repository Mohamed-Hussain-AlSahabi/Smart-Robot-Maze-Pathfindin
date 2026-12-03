# This file contains the maze and some simple helper functions.

# 0 means normal floor
# 1 means wall
# 2 means rough floor (cost = 2)

maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 2, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 2, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

start = (1, 1)
goal = (13, 19)


# Return the cells around the current cell.
def get_neighbors(maze, position):
    row, col = position

    moves = [
        (-1, 0),  # up
        (0, 1),   # right
        (1, 0),   # down
        (0, -1)   # left
    ]

    result = []

    for move in moves:
        new_row = row + move[0]
        new_col = col + move[1]

        if new_row >= 0 and new_row < len(maze):
            if new_col >= 0 and new_col < len(maze[0]):
                if maze[new_row][new_col] != 1:
                    result.append((new_row, new_col))

    return result


# Cost of entering a cell.
def get_cost(maze, position):
    row, col = position

    if maze[row][col] == 2:
        return 2

    return 1


# Calculate the total cost of a path.
def calculate_path_cost(maze, path):
    total = 0

    for i in range(1, len(path)):
        total = total + get_cost(maze, path[i])

    return total


# Manhattan distance for A*.
def manhattan_distance(first, second):
    return abs(first[0] - second[0]) + abs(first[1] - second[1])


# Build the path from goal back to start.
def make_path(parent, goal):
    path = []

    if goal not in parent:
        return path

    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path
