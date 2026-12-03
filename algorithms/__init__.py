# Import the search functions from each file.

from .bfs import bfs_search
from .dfs import dfs_search
from .ucs import ucs_search
from .astar import astar_search
from .genetic import genetic_search

# These names are used by the GUI.
ALGORITHMS = {
    "BFS": bfs_search,
    "DFS": dfs_search,
    "UCS": ucs_search,
    "A*": astar_search,
    "Genetic Algorithm": genetic_search
}
