import random
import math

random.seed(42)

cities = [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)]
n = len(cities)

distance = [
    [math.dist(cities[i], cities[j]) for j in range(n)]
    for i in range(n)
]

pheromone = [[1.0] * n for _ in range(n)]

alpha, beta, rho = 1, 2, 0.5
best_path = None
best_distance = float("inf")

for iteration in range(100):
    solutions = []

    for ant in range(20):
        path = [0]
        unvisited = list(range(1, n))

        while unvisited:
            current = path[-1]

            probabilities = [
                pheromone[current][j] ** alpha
                * (1 / distance[current][j]) ** beta
                for j in unvisited
            ]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            path.append(next_city)
            unvisited.remove(next_city)

        path.append(0)

        length = sum(
            distance[a][b] for a, b in zip(path, path[1:])
        )

        solutions.append((path, length))

        if length < best_distance:
            best_path = path[:]
            best_distance = length

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Pheromone deposition
    for path, length in solutions:
        for a, b in zip(path, path[1:]):
            pheromone[a][b] += 1 / length
            pheromone[b][a] += 1 / length

print("Shortest route:", best_path)
print("Total distance:", round(best_distance, 2))