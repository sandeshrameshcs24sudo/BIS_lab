import random
import math

random.seed(42)

stores = [(0, 5), (10, 5), (5, 0), (5, 10)]

def fitness(position):
    return sum(math.dist(position, s) for s in stores)

n = 30
iterations = 100

wolves = [
    [random.uniform(0, 10), random.uniform(0, 10)]
    for _ in range(n)
]

best = min(wolves, key=fitness)[:]

for t in range(iterations):
    wolves.sort(key=fitness)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    a = 2 * (1 - t / (iterations - 1))
    new_wolves = []

    for wolf in wolves:
        new_position = []

        for d in range(2):
            positions = []

            for leader in [alpha, beta, delta]:
                r1, r2 = random.random(), random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader[d] - wolf[d])
                X = leader[d] - A * D

                positions.append(X)

            value = sum(positions) / 3
            new_position.append(max(0, min(10, value)))

        new_wolves.append(new_position)

    wolves = new_wolves
    current = min(wolves, key=fitness)

    if fitness(current) < fitness(best):
        best = current[:]

print("Optimal warehouse location:",
      [round(x, 2) for x in best])

print("Minimum total distance:",
      round(fitness(best), 2))