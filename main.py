# Test the algorithms without opening the GUI.

from algorithms import ALGORITHMS
from problem import maze, start, goal, calculate_path_cost

for name in ALGORITHMS:
    search_function = ALGORITHMS[name]
    result = search_function(maze, start, goal)

    print("Algorithm:", name)
    print("Found:", result["found"])
    print("Steps:", len(result["path"]) - 1)
    print("Path cost:", calculate_path_cost(maze, result["path"]))
    print("Explored cells:", len(result["explored"]))
    print("--------------------------")
