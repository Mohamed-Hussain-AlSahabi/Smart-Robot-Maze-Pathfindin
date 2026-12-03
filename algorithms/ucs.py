# Uniform Cost Search
# UCS chooses the cell with the lowest total cost.

from problem import get_neighbors, get_cost, make_path

def ucs_search(maze, start, goal):
    open_list = [start]

    parent = {start: None}
    cost_so_far = {start: 0}
    explored = []

    while len(open_list) > 0:
        # Find the cell with the smallest cost.
        current = open_list[0]

        for cell in open_list:
            if cost_so_far[cell] < cost_so_far[current]:
                current = cell

        open_list.remove(current)
        explored.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        for next_cell in neighbors:
            new_cost = cost_so_far[current] + get_cost(maze, next_cell)

            if next_cell not in cost_so_far:
                cost_so_far[next_cell] = new_cost
                parent[next_cell] = current
                open_list.append(next_cell)

            elif new_cost < cost_so_far[next_cell]:
                cost_so_far[next_cell] = new_cost
                parent[next_cell] = current

                if next_cell not in open_list:
                    open_list.append(next_cell)

    path = make_path(parent, goal)

    return {
        "path": path,
        "explored": explored,
        "found": len(path) > 0,
        "algorithm": "UCS"
    }
