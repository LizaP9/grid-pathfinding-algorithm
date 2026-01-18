from turtle import window_height
import matplotlib.pyplot as plt
import numpy as np
from occupancy_grid import OccupancyGrid


def visualize_grid(occupancy_grid, start=None, goal=None, path=None):

    fig, ax = plt.subplots()

    # Display the map (0=white, 1=black)
    ax.imshow(occupancy_grid.grid, 
                cmap='gray_r', 
                origin='upper',
                extent=[0, occupancy_grid.width, occupancy_grid.height, 0])

    if path:
        path_x = [node[0] + 0.5 for node in path]  # +0.5 to center in the cell
        path_y = [node[1] + 0.5 for node in path]
        
        ax.plot(path_x, path_y, 'b-', linewidth=2, label='Path')
        ax.plot(path_x, path_y, 'bo', markersize=6)

    if start:
        ax.plot(start[0] + 0.5, start[1] + 0.5, 'go', markersize=12, label='Start', markeredgecolor='black', markeredgewidth=1)

    if goal:
        ax.plot(goal[0] + 0.5, goal[1] + 0.5, 'ro', markersize=12, label='Goal', markeredgecolor='black', markeredgewidth=1)



    ax.set_xticks(range(occupancy_grid.width))
    ax.set_yticks(range(occupancy_grid.height))
    ax.grid(True)

    plt.show()


def visualize_distances(occupancy_grid, pathfinder, start=None, goal=None):
    """
    Visualizes weights (distances) for all cells in the grid.
    
    Args:
        occupancy_grid: OccupancyGrid object
        pathfinder: Pathfinder object with computed distances
        start: start position (col, row)
        goal: goal position (col, row)
    """
    fig, ax = plt.subplots(figsize=(10,8))

    weights_grid = np.full((occupancy_grid.height, occupancy_grid.width), np.nan)

    for col in range(occupancy_grid.width):
        for row in range(occupancy_grid.height):
            if (col, row) in pathfinder.distances:
                weight = pathfinder.distances[(col, row)]
                if weight != np.inf:
                    weights_grid[row, col] = weight

    mask = occupancy_grid.grid == 1
    
    # First display obstacles in black
    # Create an array where obstacles = 0 (black), rest = NaN (transparent)
    obstacles_grid = np.full((occupancy_grid.height, occupancy_grid.width), np.nan)
    obstacles_grid[mask] = 0
    # Use a mask to display only obstacles
    masked_obstacles = np.ma.masked_where(np.isnan(obstacles_grid), obstacles_grid)
    # Use a grayscale colormap where 0 = black
    ax.imshow(masked_obstacles, 
              cmap='gray',
              vmin=0, vmax=1,
              origin='upper',
              extent=[0, occupancy_grid.width, occupancy_grid.height, 0],
              interpolation='nearest',
              alpha=1.0)
    
    weights_grid[mask] = np.nan

    im = ax.imshow(weights_grid, 
                   cmap='RdYlGn_r',  # Green (low weight) -> Red (high weight)
                   origin='upper',
                   extent=[0, occupancy_grid.width, occupancy_grid.height, 0],
                   interpolation='nearest',
                   alpha=0.8)


    for col in range(occupancy_grid.width):
        for row in range(occupancy_grid.height):
            if occupancy_grid.grid[row, col] == 1:
                # Obstacle - show X
                ax.text(col + 0.5, row + 0.5, 'X', 
                       ha='center', va='center', 
                       fontsize=8, fontweight='bold', color='black')
            elif (col, row) in pathfinder.distances:
                weight = pathfinder.distances[(col, row)]
                if weight != np.inf:
                    # Show weight rounded to 1 decimal place
                    ax.text(col + 0.5, row + 0.5, f'{weight:.1f}', 
                           ha='center', va='center', 
                           fontsize=7, color='white', fontweight='bold')
            else:
                # Unreachable cell
                ax.text(col + 0.5, row + 0.5, '∞', 
                        ha='center', va='center', 
                        fontsize=8, color='gray')

    if start:
        ax.plot(start[0] + 0.5, start[1] + 0.5, 'go', 
               markersize=15, label='Start', 
               markeredgecolor='black', markeredgewidth=2)
    
    if goal:
        ax.plot(goal[0] + 0.5, goal[1] + 0.5, 'ro', 
               markersize=15, label='Goal', 
               markeredgecolor='black', markeredgewidth=2)

    ax.set_xticks(range(occupancy_grid.width))
    ax.set_yticks(range(occupancy_grid.height))
    ax.grid(True)

    plt.show()

