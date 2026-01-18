import numpy as np
import time
from occupancy_grid import OccupancyGrid
from visualization import visualize_grid, visualize_distances
from dijkstra_pathfinding import Pathfinder



def create_map(width, height, obstacles):
    map = np.zeros((width, height), dtype=int)
    for col, row in obstacles:
        map[row, col] = 1

    return map

# ========== TEST 1: Simple case ==========
# obstacles = [(4, 4)]
# start_pos = (0, 0)
# goal_pos = (9, 9)

# grid_array = create_map(10, 10, obstacles)

# ========== TEST 2: Diagonal walls ==========
# obstacles = obstacles = [(1, 6), (2, 5), (3, 4), (4,3), (5, 2), (5, 6), (6, 5), (7, 4), (8, 3), (9,2)]
# start_pos = (0, 0)
# goal_pos = (9, 9)

# grid_array = create_map(10, 10, obstacles)

# ========== TEST 3: Complex maze ==========
# obstacles = [
#     (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
#     (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
#     (3, 3), (4, 3), (5, 3), (6, 3), (7, 3),
#     (6, 0), (6, 1)
# ]
# start_pos = (0, 0)
# goal_pos = (9, 9)

# grid_array = create_map(10, 10, obstacles)

# ========== TEST 4: Narrow passage ==========
# obstacles = [
#     (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5),
#     (5, 5), (5, 6), (5, 7), (5, 8), (5, 9)
# ]
# start_pos = (0, 0)
# goal_pos = (9, 9)

# grid_array = create_map(10, 10, obstacles)

# ========== TEST 5: Narrow passage ==========
obstacles = []
# Create a maze with passages - use a "snake" pattern with obstacles

# Vertical walls with passages (every 5-10 cells)
for row in range(0, 30, 10):
    for col in [5, 15, 25]:
        for r in range(row, min(row + 8, 30)):  # Wall of 8 cells, leave a passage
            if r != row + 4:  # Leave a passage in the middle
                obstacles.append((col, r))

# Horizontal walls with passages
for col in range(0, 30, 10):
    for row in [5, 15, 25]:
        for c in range(col, min(col + 8, 30)):  # Wall of 8 cells
            if c != col + 4:  # Leave a passage in the middle
                obstacles.append((c, row))

# Additional blocks for complexity (not blocking all paths)
# Blocks in different parts of the maze
obstacles.extend([
    # Blocks in the left part
    (8, 12), (8, 13), (9, 12), (9, 13),
    (8, 22), (8, 23), (9, 22), (9, 23),
    
    # Blocks in the right part
    (18, 12), (18, 13), (19, 12), (19, 13),
    (18, 22), (18, 23), (19, 22), (19, 23),
    
    # Blocks in the center
    (28, 18), (28, 19), (29, 18), (29, 19),
    
    # Additional obstacles for complexity
    (13, 7), (14, 7), (15, 7),
    (23, 17), (24, 17), (25, 17),
])

start_pos = (0, 0)
goal_pos = (29, 29)

grid_array = create_map(30, 30, obstacles)

#============================================

occupancy_grid = OccupancyGrid(grid_array)


pathfinder = Pathfinder(occupancy_grid)

start_time = time.perf_counter()
path = pathfinder.find_path(start_pos, goal_pos)
end_time = time.perf_counter()

elapsed_time = end_time - start_time

path_weight = pathfinder.distances[goal_pos]

print("Found path:", path)
print("Cost:", path_weight)
print(f"Execution time of Dijkstra's algorithm: {elapsed_time:.6f} sec ({elapsed_time * 1000:.3f} ms)")


visualize_grid(occupancy_grid, start_pos, goal_pos, path)

# visualize_distances(occupancy_grid, pathfinder, start_pos, goal_pos)

# print("Script started!")
# print(occupancy_grid.grid)
# print (occupancy_grid.width)
# print(occupancy_grid.get_neighbors(0,0))