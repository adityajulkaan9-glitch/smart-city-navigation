"""Shortest-route demo for a small smart city road network."""

from __future__ import annotations

import heapq
from collections import defaultdict


class CityMap:
    """Undirected weighted graph; edge weights represent distance in km."""

    def __init__(self) -> None:
        self.roads: dict[str, list[tuple[str, float]]] = defaultdict(list)

    def add_road(self, place_a: str, place_b: str, distance_km: float) -> None:
        if distance_km < 0:
            raise ValueError("Road distance cannot be negative.")
        self.roads[place_a].append((place_b, distance_km))
        self.roads[place_b].append((place_a, distance_km))

    def shortest_route(self, start: str, destination: str) -> tuple[list[str], float] | None:
        """Return (route, distance) or None if no route connects the places."""
        distances = {start: 0.0}
        previous: dict[str, str] = {}
        queue: list[tuple[float, str]] = [(0.0, start)]

        while queue:
            distance, place = heapq.heappop(queue)
            if distance > distances.get(place, float("inf")):
                continue
            if place == destination:
                route = [destination]
                while route[-1] != start:
                    route.append(previous[route[-1]])
                route.reverse()
                return route, distance

            for neighbor, road_length in self.roads[place]:
                candidate = distance + road_length
                if candidate < distances.get(neighbor, float("inf")):
                    distances[neighbor] = candidate
                    previous[neighbor] = place
                    heapq.heappush(queue, (candidate, neighbor))

        return None


def build_demo_city() -> CityMap:
    city = CityMap()
    for a, b, km in [
        ("Central Station", "City Hall", 2.0),
        ("Central Station", "Tech Park", 5.0),
        ("City Hall", "Hospital", 3.0),
        ("City Hall", "Market", 1.5),
        ("Market", "Hospital", 2.0),
        ("Market", "Tech Park", 2.5),
        ("Hospital", "University", 4.0),
        ("Tech Park", "University", 3.0),
    ]:
        city.add_road(a, b, km)
    return city


def main() -> None:
    city = build_demo_city()
    start, destination = "Central Station", "University"
    result = city.shortest_route(start, destination)
    if result is None:
        print(f"No route found from {start} to {destination}.")
        return
    route, distance = result
    print("Smart City Navigation")
    print("Route:", " -> ".join(route))
    print(f"Total distance: {distance:g} km")


if __name__ == "__main__":
    main()
