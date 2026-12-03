# A* Search
# A* uses the path cost plus the distance to the goal.

from problem import get_neighbors, get_cost, manhattan_distance, make_path

def astar_search(maze, start, goal):
    open_list = [start]

    parent = {start: None}
    cost_so_far = {start: 0}
    explored = []

    while len(open_list) > 0:
        # Choose the cell with the smallest F value.
        current = open_list[0]
        current_value = cost_so_far[current] + manhattan_distance(current, goal)

        for cell in open_list:
            value = cost_so_far[cell] + manhattan_distance(cell, goal)

            if value < current_value:
                current = cell
                current_value = value

        open_list.remove(current)
        explored.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        for next_cell in neighbors:
            new_cost = cost_so_far[current] + get_cost(maze, next_cell)

            if next_cell not in cost_so_far or new_cost < cost_so_far[next_cell]:
                cost_so_far[next_cell] = new_cost
                parent[next_cell] = current

                if next_cell not in open_list:
                    open_list.append(next_cell)

    path = make_path(parent, goal)

    return {
        "path": path,
        "explored": explored,
        "found": len(path) > 0,
        "algorithm": "A*"
    }
