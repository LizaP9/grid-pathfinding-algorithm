# Pathfinding with Dijkstra's Algorithm

Implementation of Dijkstra's algorithm for finding the shortest path on a grid with obstacles. Supports 8-directional movement (orthogonal and diagonal) with obstacle handling.

## Requirements

- Python 3.7+
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- pygame >= 2.5.0

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
```

Or download the repository as a ZIP file and extract it.

2. Install dependencies:
```bash
cd Dijkstra
pip install -r requirements.txt
```

## Usage

```bash
python3 main.py
```

Configure parameters in `main.py`:
- `obstacles` — list of obstacle coordinates `(col, row)`
- `start_pos` — starting position `(col, row)`
- `goal_pos` — target position `(col, row)`

The program will output the found path, its cost, execution time, and display a visualization of the grid with the route.

## Project Structure

- `dijkstra_pathfinding.py` — Dijkstra's algorithm implementation
- `occupancy_grid.py` — grid representation with obstacles
- `visualization.py` — path and distance visualization
- `main.py` — usage example
