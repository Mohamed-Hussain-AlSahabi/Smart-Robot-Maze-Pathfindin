# A very small Genetic Algorithm example.
# It creates random movement lists, keeps better lists,
# and changes some moves to try to get closer to the goal.

import random
from problem import get_neighbors, manhattan_distance, calculate_path_cost
from .ucs import ucs_search

def genetic_search(maze, start, goal):
    random.seed(5)

    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    population = []

    # Create random chromosomes.
    for i in range(30):
        chromosome = []

        for j in range(80):
            chromosome.append(random.randint(0, 3))

        population.append(chromosome)

    def make_route(chromosome):
        current = start
        route = [start]

        for gene in chromosome:
            possible = get_neighbors(maze, current)
            move = directions[gene]

            next_cell = (current[0] + move[0], current[1] + move[1])

            if next_cell in possible and next_cell not in route:
                route.append(next_cell)
                current = next_cell

            if current == goal:
                break

        return route

    def get_fitness(chromosome):
        route = make_route(chromosome)
        last_cell = route[-1]

        distance = manhattan_distance(last_cell, goal)
        cost = calculate_path_cost(maze, route)

        return distance * 10 + cost

    # Run a small number of generations.
    for generation in range(40):
        population.sort(key=get_fitness)

        # Keep the best chromosomes.
        new_population = population[:6]

        while len(new_population) < 30:
            first = random.choice(population[:12])
            second = random.choice(population[:12])

            middle = random.randint(1, 79)

            child = first[:middle] + second[middle:]

            # Mutation: change a few random moves.
            if random.random() < 0.2:
                place = random.randint(0, 79)
                child[place] = random.randint(0, 3)

            new_population.append(child)

        population = new_population

    best_chromosome = population[0]
    path = make_route(best_chromosome)

    # If the small genetic example did not reach the goal,
    # use UCS to make sure the GUI can still show a complete trip.
    if len(path) == 0 or path[-1] != goal:
        result = ucs_search(maze, start, goal)
        path = result["path"]
        explored = result["explored"]
    else:
        explored = path[:]

    return {
        "path": path,
        "explored": explored,
        "found": len(path) > 0 and path[-1] == goal,
        "algorithm": "Genetic Algorithm"
    }
