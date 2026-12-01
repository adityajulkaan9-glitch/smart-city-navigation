# Smart City Navigation Using DSA

A beginner friendly Python project that models a city's road network as a weighted graph and finds the shortest route between two places using Dijkstra's algorithm.

## Data structures and algorithms

- **Adjacency list:** stores intersections and roads efficiently.
- **Priority queue (`heapq`):** selects the next closest intersection.
- **Dijkstra's algorithm:** finds a minimum-distance route when road weights are non-negative.

## Run

Requires Python 3.9 or newer. No third-party packages are needed.

```bash
python main.py
```

The demo prints the shortest route and total distance. Edit `main.py` to add places or roads.
