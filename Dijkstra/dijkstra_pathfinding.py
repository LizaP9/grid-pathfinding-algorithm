import numpy as np
import heapq
from occupancy_grid import OccupancyGrid


class Pathfinder:
    def __init__(self, occupancy_grid):
        self.occupancy_grid = occupancy_grid

        self.distances = {} # distances = dict() - minimum distances to each cell
        self.came_from = {} # predecessors for path reconstruction
        # visited =

    
    def find_path(self, start, goal, heuristic=None):
        # If heuristic=None -> Dijkstra
        # If heuristic is provided -> A*

        for col in range(self.occupancy_grid.width):
            for row in range(self.occupancy_grid.height):
                if self.occupancy_grid.is_usable(col, row):
                    self.distances[(col, row)] = np.inf

        self.distances[start] = 0 

        visited = set() 
        priority_queue = []
        heapq.heappush(priority_queue, (0, start))



        while priority_queue:
            distance, current = heapq.heappop(priority_queue)
            if current in visited:
                continue
            elif current == goal:
                visited.add(current)
                break
            visited.add(current)
            for neighbor in self.occupancy_grid.get_neighbors(current[0], current[1]):
                neighbor_col, neighbor_row, cost = neighbor
                neighbor_node = (neighbor_col, neighbor_row)
                if neighbor_node in visited:
                    continue
                new_distance = self.distances[current] + cost

                if new_distance < self.distances[neighbor_node]:
                    self.distances[neighbor_node] = new_distance
                    self.came_from[neighbor_node] = current
                    heapq.heappush(priority_queue, (new_distance, neighbor_node))

        if goal in visited or goal == start:
            found_path = self.reconstruct_path(goal)
            return found_path
        else:
            return None
        
    
    def reconstruct_path(self, current):
        path = []
        while current is not None:
            path.insert(0, current)
            if current not in self.came_from:
                break
            current = self.came_from[current]
        return path


