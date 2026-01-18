import numpy as np


class OccupancyGrid:

    _ORTHOGONAL_COST = 1.0
    _DIAGONAL_COST = np.sqrt(2)  # Calculated ONCE
    
    _DIRECTIONS = [
        (1, 0, _ORTHOGONAL_COST),
        (-1, 0, _ORTHOGONAL_COST),
        (0, 1, _ORTHOGONAL_COST),
        (0, -1, _ORTHOGONAL_COST),
        (1, 1, _DIAGONAL_COST),
        (1, -1, _DIAGONAL_COST),
        (-1, 1, _DIAGONAL_COST),
        (-1, -1, _DIAGONAL_COST),
    ]

    def __init__(self, grid_array):
        # grid_array - numpy array (0 = free, 1 = obstacle)
        self.grid = grid_array

        self.height = grid_array.shape[0] 
        self.width = grid_array.shape[1]

    def is_usable(self, col, row):
        # x=row, y=col - cell coordinates,
        # because numpy row represents rows, and col - columns
        if not(0 <= row < self.height and 0 <= col < self.width):
            return False
        return self.grid[row, col] == 0
    
    def get_neighbors(self, col, row):
        neighbors = []

        for dcol, drow, cost in self._DIRECTIONS:
            new_col = col + dcol
            new_row = row + drow
            if not self.is_usable(new_col, new_row):
                continue
            # Check to avoid stepping over obstacles diagonally
            if dcol != 0 and drow != 0:  # this is a diagonal direction
            # Check two orthogonal neighbors
            # For example, for (1, 1) we check (1, 0) and (0, 1)
                if not self.is_usable(col + dcol, row):  # first orthogonal neighbor
                    continue
                if not self.is_usable(col, row + drow):  # second orthogonal neighbor
                    continue
            
            neighbors.append((new_col, new_row, cost))
        
        return neighbors





        





    